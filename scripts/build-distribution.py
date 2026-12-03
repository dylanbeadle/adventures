#!/usr/bin/env python3
"""Builds the published catalogue (Spatial GM D147: packs share files by content, not by dependencies).

  python3 scripts/build-distribution.py            # local: a complete catalogue in dist/
  RELEASE_TAG=v1.0.7 GITHUB_REPOSITORY=owner/repo python3 scripts/build-distribution.py   # the Action

Every pack (an adventure, a kit, a kit's group, a hero) stays a self-contained folder. The build lists
each pack's files by SHA-256 (`packs/<pack hash>.json`) and groups the files by the set of packs using
them into archives named by their contents (`<archive id>.aar`, LZFSE Apple Archive, each file stored
flat under its own hash). An app downloads only the archives holding files it doesn't have yet.

Local mode writes dist/: manifest.json (archive URLs relative to it), archives/, packs/, covers/,
thumbs/ and index.html. Point the app at that folder (or a copy in iCloud Drive) as a source.

Release mode (RELEASE_TAG set) writes docs/ for GitHub Pages: the same files without the archives,
whose URLs point at releases. An archive already in the previous docs/manifest.json keeps its URL
and isn't rebuilt; only new archives are built, into dist/release/, for the Action to upload.

The index (`index/<sha256>.json`, named in the manifest's `index`) lists every kit piece with its
metadata (tags, `same-as` id, size, footprint, packs) and every pack's summary, for searching the
whole catalogue at once, and the files each piece needs. Those files are also published in blobs
(`<sha256>.blob`): each file deflated on its own (or stored, when that doesn't help) and laid end to
end, a piece's files together, so the app fetches one piece with an HTTP Range request. A blob holds
only files no earlier blob has; the index says where each file is (blob, offset, length).

Kit models are cooked first (Spatial GM D154): `scripts/model-cook.swift`, generated from the app's own cook code, turns
each source layer and its material library into a flattened layer and its compressed textures, in a cache (`COOK_CACHE`)
keyed by what went in, so only what changed is cooked. Packs publish those in place of the sources: the layer at its
`model:` path, and `<name>.cooked/` beside it. Needs macOS 27 (USDKit).
"""
import hashlib
import html
import json
import re
import zlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogue  # noqa: E402

ROOT = catalogue.ROOT
MANIFEST_VERSION = 2
INDEX_VERSION = 1


def sha256_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            hasher.update(chunk)
    return hasher.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# ModelPackages.version in the app: part of a package's id.
PACKAGE_VERSION = "3"


def asset_id(digest: bytes) -> str:
    """AssetImport.id in the app: a hash's first 8 bytes as hex, never zero."""
    value = int.from_bytes(digest[:8], "big") or 1
    return f"{value:016x}"


def package_asset_id(layer_sha256: str) -> str:
    """The id every device gives a model from its layer (ModelPackages.id(forSource:)). Used to find a model by id (D156)."""
    source = asset_id(bytes.fromhex(layer_sha256))
    return asset_id(hashlib.sha256(f"spatialgm-package-{PACKAGE_VERSION}-{source}".encode()).digest())


class Pack:
    """One pack: its folder name when installed, and where each of its files comes from."""

    def __init__(self, *, id, kind, collection, name, folder, summary="", tags=(), part_of=None,
                 template=False, opens_first=False, author="", cover=None):
        self.id, self.kind, self.collection, self.name, self.folder = id, kind, collection, name, folder
        self.summary, self.tags, self.part_of, self.author = summary, list(tags), part_of, author
        self.template, self.opens_first, self.cover = template, opens_first, cover
        self.sources = {}    # path inside the pack → file on disk
        self.contents = []   # the pieces, for browsing before downloading

    def add_folder(self, folder: Path, only=None):
        for path in sorted(folder.rglob("*")):
            rel = path.relative_to(folder)
            if path.is_file() and catalogue.included(rel) and (only is None or str(rel) in only):
                self.sources[str(rel)] = path

    def listing(self, hashes):
        files = [{"path": p, "size": self.sources[p].stat().st_size, "sha256": hashes[self.sources[p]]}
                 for p in sorted(self.sources)]
        body = {"id": self.id, "folder": self.folder, "files": files}
        if self.contents:
            body["contents"] = self.contents
        # The pack hash names exactly this folder and these files.
        identity = json.dumps({"folder": self.folder, "files": files}, sort_keys=True, separators=(",", ":"))
        return sha256_text(identity), body


COOK_CACHE = Path(os.environ.get("COOK_CACHE", Path.home() / "Library/Caches/SpatialGM-Cook"))


def cook_kits(kits, work: Path) -> dict:
    """Cooks every kit piece's model not already cached. Returns {kit folder: {model path: (layer, cooked folder)}}."""
    tool_source = ROOT / "scripts/model-cook.swift"
    tool_hash = sha256_file(tool_source)
    found, jobs = {}, []
    for kit in kits:
        models = {p.model for g in kit.groups for p in g.pieces if Path(p.model).suffix in (".usd", ".usda", ".usdc")}
        library = sorted(f for f in (kit.folder / "media").rglob("*")
                         if f.is_file() and catalogue.included(f.relative_to(kit.folder))
                         and str(f.relative_to(kit.folder)) not in models)
        library_hash = sha256_text("\n".join(f"{f.relative_to(kit.folder)} {sha256_file(f)}" for f in library))
        found[kit.folder] = {}
        for model in sorted(models):
            key = sha256_text(f"{tool_hash} {library_hash} {sha256_file(kit.folder / model)}")
            place = COOK_CACHE / key[:2] / key
            found[kit.folder][model] = (place / "layer.usd", place / "cooked")
            if not (place / "cooked/cooked.txt").exists():
                jobs.append((kit.folder / model, place))
    print(f"cooking {len(jobs)} of {sum(map(len, found.values()))} models", flush=True)
    if jobs:
        tool = work / "model-cook"
        subprocess.run(["xcrun", "swiftc", "-O", "-enable-bare-slash-regex", str(tool_source), "-o", str(tool)], check=True)
        # A process per core: a USD stage isn't to be shared between threads, and one crash loses one batch only.
        width = max(1, min(os.cpu_count() or 1, 8))
        running = []
        for i in range(width):
            lines = "".join(f"{source}\t{place / 'layer.usd'}\t{place / 'cooked'}\n" for source, place in jobs[i::width])
            process = subprocess.Popen([str(tool)], stdin=subprocess.PIPE, text=True)
            process.stdin.write(lines)
            process.stdin.close()
            running.append(process)
        if any([p.wait() != 0 for p in running]):
            raise SystemExit("cooking failed (see above)")
    return found


def use_cooked(pack, cooked: dict):
    """A kit pack's models as cooked: nothing else under media/, since the layers no longer read a library."""
    for path in [p for p in pack.sources if p.startswith("media/") and p not in cooked]:
        del pack.sources[path]
    for path in [p for p in pack.sources if p in cooked]:
        layer, folder = cooked[path]
        pack.sources[path] = layer
        for file in sorted(folder.rglob("*")):
            if file.is_file():
                pack.sources[str(Path(path).with_suffix(".cooked") / file.relative_to(folder))] = file


def yaml_quote(text) -> str:
    """A YAML double-quoted scalar (format 3 front matter): backslash and double quote escaped."""
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'


_PLAIN_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._'()/+&-]*$")


def yaml_text(text) -> str:
    """Front-matter text for a format-3 file: plain when that is safe YAML (no comma, colon, ` #`, indicator or
    yes/no/on/off word), else double-quoted."""
    s = str(text)
    plain = (_PLAIN_OK.match(s) and not s.endswith(":") and " #" not in s and s.lower() not in
             {"yes", "no", "on", "off", "true", "false", "null", "y", "n"} and not s.replace(".", "", 1).isdigit())
    return s if plain else yaml_quote(s)


def piece_contents(pieces):
    return [{"name": p.name, "kind": "creature" if p.file.startswith("creatures/") else "scenery",
             "thumb": f"thumbs/{p.thumb}.jpg", "tags": p.tags} for p in pieces]


def group_markdown(group) -> str:
    kit = group.kit
    noun = catalogue.KIT_KINDS[kit.name][0].lower()
    names = ", ".join(p.name for p in group.pieces)
    count = len(group.pieces)
    summary = f"{count} {group.name.lower()} {noun if count != 1 else noun.rstrip('s')} from the {kit.name}."
    return f"""---
format: 3
name: {yaml_text(group.title)}
id: {group.id}
author: 3DAssets
cover: cover.jpg
summary: {yaml_quote(summary)}
---
# {group.title}

The {group.name} group of the {kit.name}: {count} pieces to take from the Bookshelf into your campaign
(D139). The {kit.name} has the same pieces; with both on a device, their files are stored once.

Pieces: {names}.

Models are procedural reconstructions; see the 3DAssets repository's RIGHTS_PROVENANCE_REVIEW.txt.
"""


def core_pack(kits, generated: Path, cooked: dict):
    """Curated starter kit (kits/core-tiles.json): reuses cooked files from Tiles Kit and Props Kit (D147)."""
    spec_path = ROOT / "kits/core-tiles.json"
    if not spec_path.exists():
        return None
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    by_kit = {k.name: k for k in kits}
    pieces_by_key = {(k.name, p.file): (k, p) for k in kits for g in k.groups for p in g.pieces}
    chosen = []
    pack_id = spec["id"]
    cover = catalogue.COVERS / f"{catalogue.slug(spec['name'])}.jpg"
    pack = Pack(id=pack_id, kind="campaign", collection="kits", name=spec["name"], folder=spec["folder"],
                summary=spec.get("summary", ""), author=spec.get("author", "3DAssets"),
                tags=["tiles", "props", "core"], cover=cover if cover.exists() else None)
    for item in spec["pieces"]:
        key = (item["kit"], item["file"])
        if key not in pieces_by_key:
            raise SystemExit(f"core-tiles.json: missing piece {key}")
        kit, piece = pieces_by_key[key]
        chosen.append(piece)
        dest_md = piece.file
        if dest_md in pack.sources:
            p = Path(dest_md)
            dest_md = str(p.with_name(f"{p.stem}-prop{p.suffix}"))
        pack.sources[dest_md] = kit.folder / piece.file
        if piece.model in cooked[kit.folder]:
            layer, folder = cooked[kit.folder][piece.model]
            pack.sources[piece.model] = layer
            for file in sorted(folder.rglob("*")):
                if file.is_file():
                    pack.sources[str(Path(piece.model).with_suffix(".cooked") / file.relative_to(folder))] = file
    made = generated / catalogue.slug(spec["name"])
    made.mkdir(parents=True, exist_ok=True)
    n_tiles = sum(1 for item in spec["pieces"] if item["kit"] == "Tiles Kit")
    n_props = len(chosen) - n_tiles
    (made / "campaign.md").write_text(
        f"""---
format: 3
name: {yaml_text(spec['name'])}
id: {pack_id}
author: {yaml_text(spec.get('author', '3DAssets'))}
cover: cover.jpg
summary: {yaml_quote(spec.get('summary', ''))}
---
# {spec['name']}

A pruned starter kit combining the most-used tiles, doors, water and props ({n_tiles} tiles, {n_props} props)
from the Tiles Kit and Props Kit. Every file is shared by content hash (D147): downloading the full
Tiles Kit, Props Kit or any group pack later fetches only what isn't already here.

Models are procedural reconstructions; see the 3DAssets repository's RIGHTS_PROVENANCE_REVIEW.txt.
""",
        encoding="utf-8",
    )
    pack.sources["campaign.md"] = made / "campaign.md"
    if pack.cover:
        pack.sources["cover.jpg"] = pack.cover
    pack.contents = piece_contents(chosen)
    return pack


def collect_packs(generated: Path, cooked: dict):
    packs = []
    for folder in sorted((ROOT / "adventures").glob("*.spatialgm")):
        meta = catalogue.front_matter(folder / "campaign.md")
        pack = Pack(id=meta["id"], kind="campaign", collection="adventures", name=meta.get("name", folder.stem),
                    folder=folder.name, summary=meta.get("summary", ""), author=meta.get("author", ""),
                    template=meta.get("template") == "true", opens_first=meta.get("opens-first") == "true",
                    cover=folder / meta["cover"] if meta.get("cover") else None)
        pack.add_folder(folder)
        packs.append(pack)
    for folder in sorted((ROOT / "sounds").glob("*.spatialgm")):
        meta = catalogue.front_matter(folder / "campaign.md")
        pack = Pack(id=meta["id"], kind="campaign", collection="sounds", name=meta.get("name", folder.stem),
                    folder=folder.name, summary=meta.get("summary", ""), author=meta.get("author", ""),
                    cover=folder / meta["cover"] if meta.get("cover") else None)
        pack.add_folder(folder)
        packs.append(pack)
    for folder in sorted((ROOT / "moods").glob("*.spatialgm")):
        meta = catalogue.front_matter(folder / "campaign.md")
        pack = Pack(id=meta["id"], kind="campaign", collection="moods", name=meta.get("name", folder.stem),
                    folder=folder.name, summary=meta.get("summary", ""), author=meta.get("author", ""),
                    cover=folder / meta["cover"] if meta.get("cover") else None)
        pack.add_folder(folder)
        packs.append(pack)
    all_kits = catalogue.kits()
    if core := core_pack(all_kits, generated, cooked):
        packs.append(core)
    for kit in all_kits:
        meta = catalogue.front_matter(kit.folder / "campaign.md")
        noun, collection = catalogue.KIT_KINDS[kit.name]
        pack = Pack(id=kit.id, kind="campaign", collection="kits", name=kit.name, folder=kit.folder.name,
                    summary=meta.get("summary", ""), author=meta.get("author", ""), tags=[collection],
                    cover=kit.folder / meta["cover"] if meta.get("cover") else None)
        pack.add_folder(kit.folder)
        use_cooked(pack, cooked[kit.folder])
        pack.contents = piece_contents([p for g in kit.groups for p in g.pieces])
        packs.append(pack)
        for group in kit.groups:
            made = generated / group.slug
            made.mkdir(parents=True, exist_ok=True)
            (made / "campaign.md").write_text(group_markdown(group), encoding="utf-8")
            cover = catalogue.COVERS / f"{group.slug}.jpg"
            pack = Pack(id=group.id, kind="campaign", collection=collection, name=group.title,
                        folder=f"{group.title}.spatialgm", summary=f"{len(group.pieces)} pieces from the {kit.name}.",
                        author="3DAssets", tags=[collection, group.tag], part_of=kit.id,
                        cover=cover if cover.exists() else None)
            pack.add_folder(kit.folder, only=set(group.files()) - {"campaign.md", "cover.jpg"})
            use_cooked(pack, cooked[kit.folder])
            pack.sources["campaign.md"] = made / "campaign.md"
            if pack.cover:
                pack.sources["cover.jpg"] = pack.cover
            pack.contents = piece_contents(group.pieces)
            packs.append(pack)
    for folder in sorted((ROOT / "heroes").glob("*.spatialhero")):
        meta = catalogue.front_matter(folder / "hero.md")
        pack = Pack(id=meta["id"], kind="hero", collection="heroes", name=meta.get("name", folder.stem),
                    folder=folder.name, summary=meta.get("summary", ""), tags=[meta.get("uses-rule-set", "")],
                    cover=folder / meta["cover"] if meta.get("cover") else None)
        pack.tags = [t for t in pack.tags if t]
        pack.add_folder(folder)
        packs.append(pack)
    return packs


def bundles(packs):
    heroes = [p.id for p in packs if p.kind == "hero"]
    kits = [p.id for p in packs if p.collection == "kits" and "core" not in p.tags]
    found = []
    if heroes:
        found.append({"id": "all-heroes", "name": "All Heroes", "collection": "heroes", "packs": heroes,
                      "summary": f"All {len(heroes)} heroes: pick one at the table."})
    if kits:
        found.append({"id": "all-kits", "name": "Every Kit", "collection": "kits", "packs": kits,
                      "summary": "Every tile, prop and creature: the three kits whole."})
    return found


def image_tool(work: Path) -> Path:
    out = work / "images"
    subprocess.run(["xcrun", "swiftc", "-O", str(ROOT / "scripts/images.swift"), "-o", str(out)], check=True)
    return out


def make_archive(archive_id, hashes, files_by_hash, out: Path):
    """An LZFSE Apple Archive of the files, each stored flat under its SHA-256."""
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        for h in hashes:
            shutil.copyfile(files_by_hash[h], stage / h)
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["/usr/bin/aa", "archive", "-d", str(stage), "-o", str(out), "-a", "lzfse"], check=True)


def deflated(data: bytes):
    """Raw DEFLATE (what Apple's Compression calls zlib), when it saves at least a tenth."""
    packer = zlib.compressobj(9, zlib.DEFLATED, -15)
    packed = packer.compress(data) + packer.flush()
    return (packed, 1) if len(packed) < len(data) * 0.9 else (data, 0)


def build_index(kits, packs, manifest_packs, hashes, files_by_hash, previous, blob_folder, blob_url):
    """The catalogue's index: every pack's metadata, every kit piece and the files it needs, and where
    each of those files is in the blobs. Files no earlier blob has (`previous`: the last index) go into
    a new blob in blob_folder. Returns the index and the new blob, if any."""
    position = {p["id"]: i for i, p in enumerate(manifest_packs)}
    bytes_of = {p["id"]: p["bytes"] for p in manifest_packs}
    by_id = {p.id: p for p in packs}
    files, file_index = [], {}

    def file(pack, path):
        source = by_id[pack].sources[path]
        key = (path, hashes[source])
        if key not in file_index:
            file_index[key] = len(files)
            files.append({"path": path, "size": source.stat().st_size, "sha256": hashes[source]})
        return file_index[key]

    pieces, commons, order = [], [], []
    # Each cooked folder's files, without going through every file for every piece.
    cooked_files = {}
    for pack_id in (kit.id for kit in kits):
        for p in sorted(by_id[pack_id].sources):
            if ".cooked/" in p:
                cooked_files.setdefault(p[:p.index(".cooked/") + len(".cooked/")], []).append(p)
    for kit in kits:
        common = [file(kit.id, "campaign.md")]
        commons.append(common)
        for group in kit.groups:
            for piece in group.pieces:
                own = [file(kit.id, piece.file)] + ([file(kit.id, piece.model)] if piece.model in by_id[kit.id].sources else [])
                textures = str(Path(piece.model).with_suffix(".cooked")) + "/"
                own += [file(kit.id, p) for p in cooked_files.get(textures, [])]
                order += own
                entry = {"name": piece.name, "kind": "creature" if piece.file.startswith("creatures/") else "scenery",
                         "path": piece.file, "files": own, "common": len(commons) - 1,
                         "packs": [position[i] for i in sorted((group.id, kit.id), key=bytes_of.get)],
                         "thumb": f"thumbs/{piece.thumb}.jpg", "tags": piece.tags}
                if piece.model in by_id[kit.id].sources and Path(piece.model).suffix in (".usd", ".usda", ".usdc"):
                    entry["asset"] = package_asset_id(hashes[by_id[kit.id].sources[piece.model]])
                if piece.same_as:
                    entry["sameAs"] = piece.same_as
                for key in ("kind", "size", "footprint"):
                    if piece.meta.get(key): entry["category" if key == "kind" else key] = piece.meta[key]
                if piece.meta.get("overhang") == "true": entry["overhang"] = True
                pieces.append(entry)
        order += common

    # Where each file is: an earlier blob, or the new one (a piece's files side by side).
    blobs = list(previous.get("blobs", []))
    at = {f["sha256"]: f["at"] for f in previous.get("files", []) if "at" in f}
    fresh = list(dict.fromkeys(files[i]["sha256"] for i in order if files[i]["sha256"] not in at))
    final = None
    if fresh:
        blob_folder.mkdir(parents=True, exist_ok=True)
        spots, offset = {}, 0
        temp = blob_folder / "new.partial"
        hasher = hashlib.sha256()
        with open(temp, "wb") as out:
            for sha in fresh:
                data, method = deflated(files_by_hash[sha].read_bytes())
                out.write(data)
                hasher.update(data)
                spots[sha] = [offset, len(data), method]
                offset += len(data)
        blob_hash = hasher.hexdigest()
        final = blob_folder / f"{blob_hash}.blob"
        temp.replace(final)
        blobs.append({"url": blob_url(blob_hash), "bytes": offset, "sha256": blob_hash})
        for sha, (off, length, method) in spots.items():
            at[sha] = [len(blobs) - 1, off, length, method]
    for f in files:
        f["at"] = at[f["sha256"]]   # [blob, offset, length, method: 0 stored, 1 raw DEFLATE]

    index_packs = []
    for p in manifest_packs:
        entry = {k: p[k] for k in ("id", "kind", "collection", "name", "bytes") if k in p}
        for k in ("summary", "author", "tags", "pieces", "cover", "partOf"):
            if p.get(k): entry[k] = p[k]
        index_packs.append(entry)
    body = {"version": INDEX_VERSION, "packs": index_packs, "pieces": pieces, "commons": commons,
            "files": files, "blobs": blobs}
    return body, final


def previous_index_in(folder: Path, blobs_here=None) -> dict:
    """The index a catalogue folder's manifest names ({} if none). With blobs_here (a local build's dist/),
    only when every blob it lists is still there."""
    manifest = folder / "manifest.json"
    if not manifest.exists():
        return {}
    reference = json.loads(manifest.read_text()).get("index")
    path = folder / reference["url"] if reference else None
    if not path or not path.exists():
        return {}
    index = json.loads(path.read_text())
    if blobs_here and not all((blobs_here / b["url"]).exists() for b in index.get("blobs", [])):
        return {}
    return index


def size_text(n: int) -> str:
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{max(1, round(n / 1e3))} KB"


def write_index(out: Path, manifest, title):
    by_collection = {}
    for pack in manifest["packs"]:
        by_collection.setdefault(pack["collection"], []).append(pack)
    sections = []
    for c in manifest["collections"]:
        cards = []
        for p in by_collection.get(c["id"], []):
            cover = f'<img src="{html.escape(p["cover"])}" alt="" loading="lazy">' if p.get("cover") else '<div class="blank"></div>'
            pieces = f' · {p["pieces"]} pieces' if p.get("pieces") else ""
            cards.append(f'<article>{cover}<h3>{html.escape(p["name"])}</h3><p>{html.escape(p.get("summary", ""))}</p>'
                         f'<p class="meta">{size_text(p["bytes"])}{pieces}</p></article>')
        if cards:
            sections.append(f'<section><h2>{html.escape(c["name"])}</h2><p class="lede">{html.escape(c["summary"])}</p>'
                            f'<div class="grid">{"".join(cards)}</div></section>')
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
:root {{ --bg:#f6f6f8; --fg:#1d1d1f; --muted:#6e6e73; --card:#fff; --line:#e3e3e8; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#111214; --fg:#f2f2f7; --muted:#98989f; --card:#1c1d20; --line:#2c2d31; }} }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:15px/1.45 -apple-system, BlinkMacSystemFont, "SF Pro Text", sans-serif; }}
main {{ max-width:1100px; margin:0 auto; padding:32px 16px 64px; }}
h1 {{ font-size:32px; margin:0 0 4px; }} h2 {{ margin:40px 0 4px; }} .lede, .meta {{ color:var(--muted); }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(180px, 1fr)); gap:16px; margin-top:16px; }}
article {{ background:var(--card); border:1px solid var(--line); border-radius:14px; overflow:hidden; }}
article img, .blank {{ width:100%; aspect-ratio:1; object-fit:cover; display:block; background:var(--line); }}
article h3 {{ font-size:15px; margin:10px 12px 2px; }} article p {{ margin:0 12px 10px; font-size:13px; }}
code {{ font-size:13px; }}
</style></head><body><main>
<h1>{html.escape(title)}</h1>
<p class="lede">Adventures, tiles, props, creatures, heroes, sounds and moods for Spatial GM. Open the app's Downloads to get them: a pack downloads only the files your device doesn't already have. The catalogue is <a href="manifest.json"><code>manifest.json</code></a>.</p>
{"".join(sections)}
</main></body></html>
"""
    (out / "index.html").write_text(page, encoding="utf-8")


def main():
    release = os.environ.get("RELEASE_TAG")
    repository = os.environ.get("GITHUB_REPOSITORY", "dylanbeadle/adventures")
    out = ROOT / ("docs" if release else "dist")
    dist = ROOT / "dist"
    version = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else "1.0.0"

    previous = {}
    # Archives the last manifest lists keep their entry: the published ones for a release; locally dist/'s own
    # while their files are still there (nothing is read again, and dist/ may be in iCloud Drive).
    old_manifest = out / "manifest.json"
    if old_manifest.exists():
        old = json.loads(old_manifest.read_text())
        if old.get("version") == MANIFEST_VERSION:
            previous = {a["id"]: a for a in old.get("archives", []) if release or (dist / a["url"]).exists()}
    # The last index, so files already in a blob keep their place: the published one for a release; locally
    # dist/'s own, while its blobs are still there (nothing is compressed again).
    previous_index = previous_index_in(ROOT / ("docs" if release else "dist"), blobs_here=None if release else dist)

    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        packs = collect_packs(work / "generated", cook_kits(catalogue.kits(), work))

        # Every file's hash, once.
        hashes, files_by_hash = {}, {}
        for pack in packs:
            for path in pack.sources.values():
                if path not in hashes:
                    hashes[path] = sha256_file(path)
                    files_by_hash.setdefault(hashes[path], path)

        # Pack listings, and which packs use each file.
        users = {}
        listings = {}
        for pack in packs:
            pack_hash, body = pack.listing(hashes)
            listings[pack.id] = (pack_hash, body)
            for path in pack.sources.values():
                users.setdefault(hashes[path], set()).add(pack.id)

        # One archive per distinct set of packs, named by its files.
        sets = {}
        for h, ids in users.items():
            sets.setdefault(frozenset(ids), []).append(h)
        archives = []
        new = []
        for ids, contained in sorted(sets.items(), key=lambda kv: sorted(kv[1])):
            contained.sort()
            archive_id = sha256_text("\n".join(contained))
            if archive_id in previous:
                entry = dict(previous[archive_id])
                entry["contains"] = contained
            else:
                if release:
                    target = dist / "release" / f"{archive_id}.aar"
                    url = f"https://github.com/{repository}/releases/download/{release}/{archive_id}.aar"
                else:
                    target = dist / "archives" / f"{archive_id}.aar"
                    url = f"archives/{archive_id}.aar"
                if not target.exists():
                    make_archive(archive_id, contained, files_by_hash, target)
                    new.append(target)
                entry = {"id": archive_id, "url": url, "bytes": target.stat().st_size,
                         "sha256": sha256_file(target), "contains": contained}
            archives.append(entry)

        # Pack listings, covers and thumbnails beside the manifest.
        for sub in ("packs", "covers", "thumbs", "index"):
            if (out / sub).exists():
                shutil.rmtree(out / sub)
            (out / sub).mkdir(parents=True)
        images = image_tool(work)
        manifest_packs = []
        thumbs = set()
        for pack in packs:
            pack_hash, body = listings[pack.id]
            (out / "packs" / f"{pack_hash}.json").write_text(json.dumps(body, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            entry = {"id": pack.id, "kind": pack.kind, "collection": pack.collection, "name": pack.name,
                     "folder": pack.folder, "hash": pack_hash, "files": f"packs/{pack_hash}.json",
                     "bytes": sum(f["size"] for f in body["files"]), "fileCount": len(body["files"])}
            if pack.summary: entry["summary"] = pack.summary
            if pack.author: entry["author"] = pack.author
            if pack.tags: entry["tags"] = pack.tags
            if pack.part_of: entry["partOf"] = pack.part_of
            if pack.template: entry["template"] = True
            if pack.opens_first: entry["opensFirst"] = True
            if pack.contents:
                entry["pieces"] = len(pack.contents)
                thumbs.update(c["thumb"] for c in pack.contents)
            # A pack that brings no cover gets the catalogue's generic one, so every card has a picture.
            cover = pack.cover if pack.cover and pack.cover.exists() else (catalogue.COVERS / "default.jpg")
            if cover.exists():
                name = f"covers/{catalogue.slug(pack.folder.rsplit('.', 1)[0])}.jpg"
                subprocess.run([str(images), "fit", "480", str(out / name), str(cover)], check=True)
                entry["cover"] = name
            manifest_packs.append(entry)
        for thumb in sorted(thumbs):
            source = catalogue.CATALOGUE / thumb
            if source.exists():
                shutil.copyfile(source, out / thumb)

        manifest_bundles = bundles(packs)
        covers_of = {p["id"]: p.get("cover") for p in manifest_packs}
        for bundle in manifest_bundles:
            members = [str(out / covers_of[i]) for i in bundle["packs"] if covers_of.get(i)][:9]
            if members:
                name = f"covers/bundle-{bundle['id']}.jpg"
                subprocess.run([str(images), "cover", "480", str(out / name)] + members, check=True)
                bundle["cover"] = name

        if release:
            blob_folder = dist / "release"
            blob_url = lambda h: f"https://github.com/{repository}/releases/download/{release}/{h}.blob"
        else:
            blob_folder = dist / "blobs"
            blob_url = lambda h: f"blobs/{h}.blob"
        index, blob = build_index(catalogue.kits(), packs, manifest_packs, hashes, files_by_hash, previous_index, blob_folder, blob_url)
        index_text = json.dumps(index, separators=(",", ":"), ensure_ascii=False)
        index_hash = sha256_text(index_text)
        (out / "index" / f"{index_hash}.json").write_text(index_text, encoding="utf-8")
        if blob:
            new.append(blob)

        manifest = {"version": MANIFEST_VERSION, "catalogue": version, "name": "Spatial GM Adventures",
                    "collections": catalogue.COLLECTIONS, "packs": manifest_packs, "bundles": manifest_bundles,
                    "archives": archives,
                    "index": {"url": f"index/{index_hash}.json", "sha256": index_hash, "bytes": len(index_text.encode())}}
        (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        write_index(out, manifest, "Spatial GM Adventures")

    total = sum(a["bytes"] for a in archives)
    print(f"{len(packs)} packs, {len(archives)} archives ({size_text(total)}), {len(new)} new → {out.relative_to(ROOT)}/")
    print(f"index: {len(index['pieces'])} pieces, {len(index['files'])} files, {size_text(manifest['index']['bytes'])};"
          f" {len(index['blobs'])} blobs" + (f", new {blob.name} ({size_text(blob.stat().st_size)})" if blob else ""))
    for pack in manifest_packs:
        if pack["collection"] in ("adventures", "kits", "heroes"):
            print(f"  {pack['name']}: {pack['fileCount']} files, {size_text(pack['bytes'])}")


if __name__ == "__main__":
    main()
