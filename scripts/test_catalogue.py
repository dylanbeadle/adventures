"""Sample tests for catalogue.front_matter: python3 -B -I scripts/test_catalogue.py (or python3 -B -m unittest, from scripts/)."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("catalogue", Path(__file__).resolve().parent / "catalogue.py")
catalogue = importlib.util.module_from_spec(_spec)
sys.modules["catalogue"] = catalogue   # dataclasses look the module up
_spec.loader.exec_module(catalogue)


def meta_of(front: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "x.md"
        path.write_text("---\n" + front + "\n---\nbody # not touched\n", encoding="utf-8")
        return catalogue.front_matter(path)


class FrontMatterTests(unittest.TestCase):
    def test_comment_after_a_plain_value_is_removed(self):
        self.assertEqual(meta_of("name: Tavern   # the pack\ntags: [a, b] # two"), {"name": "Tavern", "tags": "[a, b]"})

    def test_hash_inside_double_quotes_is_text(self):
        self.assertEqual(meta_of('name: "C# rocks"')["name"], "C# rocks")
        self.assertEqual(meta_of('name: "Rock #1"   # a comment')["name"], "Rock #1")
        self.assertEqual(meta_of('name: "Say \\"hi\\" #2"')["name"], 'Say "hi" #2')

    def test_hash_inside_single_quotes_is_text(self):
        self.assertEqual(meta_of("name: 'Rock #1' # c")["name"], "Rock #1")

    def test_quoted_value_with_colon_and_comma(self):
        self.assertEqual(meta_of('summary: "Floors, walls: and arches"')["summary"], "Floors, walls: and arches")

    def test_strip_comment_cases(self):
        for line, want in [("a: b # c", "a: b"), ('a: "b # c" # d', 'a: "b # c"'), ("a: b#c", "a: b#c"), ("# all", ""),
                           ('a: "x\\\\" # y', 'a: "x\\\\"'), ('a: "x # y', 'a: "x # y')]:
            self.assertEqual(catalogue.strip_comment(line), want, line)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    unittest.main()
