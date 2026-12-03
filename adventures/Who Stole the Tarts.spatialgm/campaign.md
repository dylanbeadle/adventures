---
format: 3
name: Who Stole the Tarts?
summary: "A mystery in Wonderland for one to four players. The Knave of Hearts is on trial for the Queen's tarts, the White Rabbit has no evidence, and his watch is running."
uses-rule-set: wonderland
first-encounter: the-long-hall
first-node: down-the-rabbit-hole
oracle: curiouser-oracle
instruments: media/instruments/orchestra.sf2
requires: [core-sounds]
gm: person
monsters: auto
global-trackers:
  late: { name: Late, start: 0, min-value: 0, max-value: 8 }
  temper: { name: Temper, start: 0, min-value: 0, max-value: 5 }
  allies: { name: Allies, start: 0, min-value: 0, max-value: 5 }
  verdict: { name: Verdict, start: 0, min-value: 0, max-value: 4 }
  returned: { name: The tarts came back, max-value: 1 }
  carried: { name: The Knave carried them, max-value: 1 }
  hand: { name: Written by the Cook, max-value: 1 }
  motive: { name: She liked them best, max-value: 1 }
  gardeners: { name: Gardeners saved, max-value: 1 }
  cat-friend: { name: Friend of the Cat, max-value: 1 }
  duchess-friend: { name: Friend of the Duchess, max-value: 1 }
  gryphon-ride: { name: Friend of the Gryphon, max-value: 1 }
  hatter-ready: { name: The Hatter will testify, max-value: 1 }
  time-friend: { name: On good terms with Time, max-value: 1 }
  rule42: { name: Rule Forty-two settled, max-value: 1 }
  baby-saved: { name: The baby kept safe, max-value: 1 }
  alice-plays: { name: Alice is played, start: 1, max-value: 1 }
  dodo-plays: { name: The Dodo is played, start: 1, max-value: 1 }
  bill-plays: { name: Bill is played, start: 1, max-value: 1 }
  mouse-plays: { name: The Mouse is played, start: 1, max-value: 1 }
  tin-taken: { name: The tart-tin taken, max-value: 1 }
  list-taken: { name: The list taken, max-value: 1 }
  garden-seen: { name: Saw the garden early, max-value: 1 }
lists:
  clues: { name: Clues }
  threads: { name: Threads }
  record: { name: The court record }
on-event:
  creature-down: [{ if: "not alive party and not visited the-court-opens", goto: a-curious-dream }]
  room-entered The Clearing: [{ mood: table }]
  room-entered Pool of Tears: [{ soundscape: pool }]
  room-entered Kitchen: [{ mood: darkened }]
avoid: [real executions, cruelty to animals shown in detail]
license: CC-BY-4.0
author: Book to Campaign (Spatial GM)
source: https://www.gutenberg.org/ebooks/11
attribution: "Adapted from Alice's Adventures in Wonderland by Lewis Carroll (1865), public domain. Words in quotation marks that match the book are Carroll's; the rest is the adaptation's."
---
**Who Stole the Tarts?** — the Knave of Hearts is to be tried for stealing the Queen's tarts, and
the White Rabbit, Herald of the court, has no evidence at all. Alice and three friends from the
pool of tears have until his watch runs out to find out what really happened. Two or three
evenings; one to four players; a person or the AI GM.

## The secret
Nobody stole the tarts. The Queen made them "all on a summer day", tasted them, and liked the
Duchess's Cook's peppered tarts better than her own. So she had the Knave carry hers to the Cook's
kitchen to be peppered, and carry them back. The Cook sent a note with them in her own odd rhyming
hand: the unsigned verses read at the trial ("Don't let him know she liked them best"). The tarts
are on the court's table all along; the Cook says they're made of "Pepper, mostly"; the verses
aren't in the Knave's hand. The Queen would rather behead the Knave than let the King, or anyone,
know — and the Duchess boxed her ears for it.

## The four facts
Each is a flag. At the trial, each fact put on the court record (by a witness or by the heroes) adds 1 to **Verdict**, once. Every fact has at
least three ways to find it (`guide/clue-map.md` lists them all).

| Fact | Where it can be found |
|---|---|
| **The tarts came back** (`returned`) | the Herald's notes in the Rabbit's house · the Dormouse, talking in its sleep · the Hatter, helped at the tea-party · the tarts on the court's table (sniff them) |
| **The Knave carried them** (`carried`) | the Pigeon, from her tree · the Frog-Footman, who let him in · the hearts-crested tart-tin in the larder · Seven the gardener, asked about the onions |
| **The verses are in the Cook's hand** (`hand`) | with the Cook's list (the larder, or watching her write it in the kitchen): the Duchess knows the hand · the Mock Turtle reads it · compare them at court · corner the Cook with it · without the list: get the Cook to write something for the jury |
| **She liked them best** (`motive`) | the Duchess, about the box on the ears · the King, when the Cat's head is settled · the Hatter, helped at the tea-party (at court he repeats it only if Time is his friend again) · read the last verse right at court |

## The clocks
- **Late** (0–8) is the White Rabbit's watch. It rises by 1 as the heroes enter the pool of tears,
  set off on the Rabbit's errand, the wood, the Pigeon's tree, the Duchess's door, the tea-party and
  the sea-shore (each once, the first time), and on some failures. Making peace with Time takes 2
  off, once; answering the Hatter's riddle and dancing with the Gryphon take 1 off each (once). The
  seven places add up to 7 (the sea-shore is inside the garden), so a party that goes everywhere
  reaches court with one minute in hand; failures spend it, and Time can give some back. At 8,
  **"The trial's beginning!"** and everyone is swept to court with whatever they have. There isn't
  time for everything: let the players choose.
- **The Queen's temper** (0–5) rises with rudeness, with beating her at croquet, and with evidence
  bungled at court. At 3 her soldiers close in on the croquet-ground, and at court they stand beside
  the heroes and one ally loses heart. At 5 (before the trial) she sentences the whole party ("Off with their heads!"); at 5 at the end,
  the soldiers obey her even if the truth is out.
- **Allies** (0–5): the gardeners hidden, the Cat's head saved, the Duchess befriended, the Gryphon
  danced with, the Hatter helped. They stand with the heroes at the end.

## The endings
- **Nobody moves** — Verdict 3+, Allies 3+ and the Queen's temper under 5: the Knave is freed, the Queen screams "Off with her
  head!", and nobody moves. "You're nothing but a pack of cards!" — and Alice wakes on the bank.
- **The pack rises** — Verdict 3+ but fewer allies: the truth is out, but the soldiers obey. A short
  scramble with the pack, then waking.
- **You are all pardoned** — Verdict 1–2: the King pardons everyone to stop the noise — unless a hero
  is still Sentenced, when the pack flies instead. The mystery stays a mystery.
- **Sentence first** — Verdict 0: "Sentence first—verdict afterwards!" The pack flies at them.
- **A curious dream** — every hero Muddled: they wake early, on the bank.

## Running it
- The heroes are Alice, the Dodo, Bill the Lizard and the Mouse (`creatures/`): one per seat. With
  fewer players, turn the others off in Set Up's adventure flags (Alice is played, and so on): they
  stay on the bank, off every board, and don't count as the party.
- Act 1 (the hall, the pool, the bank) and Act 2 (the Rabbit's house, the wood) run in order; then
  the Cheshire Cat's crossroads opens the Duchess's kitchen and the tea-party, in any order; the door
  in a tree at the tea-party leads back to the hall and through the little door into the garden (one
  way). The court comes when Late fills or when the heroes choose to go.
- Size is a condition (Small, Tall). The rule set says what each does and what changes it.
- Nobody dies in Wonderland. At 0 Composure a hero is Muddled until someone talks sense to them. If
  every hero is Muddled at once before the trial, in a fight or not, the dream ends early
  (`a-curious-dream`); at the trial the scrambles have their own endings.
- At court, Rule Forty-two comes first: one hero answers it (Who I Am, or an argument) before any
  evidence is heard. Evidence held in the hand (the Herald's notes, the tart-tin) and allies in the
  gallery put facts on the record with no roll; a fact a player sets out in their own words, naming its source, goes on with no roll; facts merely
  asserted are argued (Nonsense or Manners
  12), and a failure raises the Queen's temper. Losing the Rule Forty-two argument also raises her
  temper (+1); it never costs Verdict.
- The skills `running-the-tarts` and `running-the-trial` (in `skills/`) are the GM's (and the AI
  GM's) short guides.

## Liberties taken with the book
Alice has three companions (all from the book), who in the book live in Wonderland; here they fall down the rabbit-hole with her and wake with her on the bank, so that every player shares the dream; the trial gets an answer, built from the book's own
unexplained clues: the tarts on the table ("Why, there they are!"), the Cook's "Pepper, mostly", the
verses not in the Knave's hand, and "Don't let him know she liked them best". Everything else that
makes a clue findable is invented, each for that reason: the Pigeon saw the Knave from her tree; the
Dormouse talks in its sleep about the dish; the Frog-Footman let the Knave in and out; Seven met him
with the onions; Pat saw him in the lane; the White Rabbit noted the tarts back on the pantry shelf;
a hearts-crested tart-tin sits in the Duchess's larder; the Cook writes her lists in verse; the
Hatter saw the Knave pass and heard the Queen praise peppered tarts at the concert; the Duchess
boxed the Queen's ears over the tarts; the King knows the Queen loves a peppered tart; the Queen, who in the book has only one way of
settling difficulties, is given a secret to keep (she still settles it the book's way); the Mock Turtle, who studied
Reeling and Writhing, reads handwriting; the Knave drops the verses in the procession (the book's
Rabbit says only that they were "picked up"); the Cheshire Cat meets the heroes at the edge of the
wood and says the tarts "went out and came back", and at court says the Queen liked them best; a
plate with the hearts crest flies out of the Duchess's kitchen; the Gryphon can talk a sentence away;
the Hatter's hats are kept in the March Hare's house; the Lory once looked through the keyhole of the
little door; Bill's slate is the only right one; Time, pleased by a guest who doesn't waste him on
riddles, gives a minute back; the Rabbit drops a royal summons in the hall; the Gryphon flies the party to court (in the book it
runs, holding Alice's hand); the Duchess, under
sentence, is shut in a locked hut by the croquet-ground (in the book she is simply in prison); and the
Duchess, who in the book flings the baby away, is grateful (in her own way) to whoever took it off her
hands.
