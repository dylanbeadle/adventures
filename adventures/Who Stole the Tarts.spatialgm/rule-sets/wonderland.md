---
name: Wonderland
health: Composure          # what health is called: how much nonsense a hero can bear
conditions:                # the order matters
  - Muddled: { icon: questionmark.circle, skips-turn: true }
  - Small: { icon: arrow.down.right.and.arrow.up.left, attacked: worse, speed: half }
  - Tall: { icon: arrow.up.left.and.arrow.down.right, attacks: better, tasks: -2 }
  - Sneezing: { icon: wind, tasks: -2 }
  - Sentenced: { icon: exclamationmark.triangle.fill }
  - Asleep: { icon: zzz, skips-turn: true, attacked: better, ends-when-hurt: true }
at-zero-health: Muddled
movement: { speed: 30 }    # feet in a turn for a creature whose file says nothing
plate: [kind, knack]
attributes:
  curiosity: { name: Curiosity }
  manners: { name: Manners }
  nonsense: { name: Nonsense }
  pluck: { name: Pluck }
  guard: { name: Guard, default: 10 }
  kind: Kind
  knack: Knack
trackers:
  comfits: { name: Comfits, icon: gift.fill }
  history: { name: Dry history, icon: book.closed.fill }
  ladder: { name: Ladder, icon: arrow.up.to.line }
  long_words: { name: Long words, icon: text.quote }
rolls:
  Test: d20
  Better: 2d20kh1
  Worse: 2d20kl1
tasks:
  test:
    roll: d20 + @attribute
    vs: difficulty
    rows:
      natural 20: "Curiouser and curiouser — it works, and something more besides."
      natural 1: "It all comes out different — it fails, and something odd happens."
      difficulty+: It works.
      else: It doesn't work.
  attack:
    roll: d20 + pluck
    vs: guard
    rows:
      natural 20: { text: A splendid stroke — double the damage dice., hit: double }
      difficulty+: { text: A hit., hit: "yes" }
      else: A miss.
combat:
  attack: attack
  reach: 5 ft
  better: 2d20kh1
  worse: 2d20kl1
license: CC0-1.0
author: Book to Campaign (Spatial GM)
---
Rules for a world where size changes and sense doesn't. Players throw their own dice; the GM (or the
story) rolls for Wonderland.

## Checks
When an outcome is uncertain, ask for `test` with the attribute that fits, against a difficulty:
**8** easy, **12** hard, **16** very hard.

- **Curiosity** — to notice, find, explore, look behind the curtain.
- **Manners** — to be polite to someone who isn't, keep your temper, persuade, curtsey to a Queen.
- **Nonsense** — to answer a riddle that has no answer, out-argue a Hatter, find the moral of a thing, invent a rule.
- **Pluck** — to run, climb, swim, dodge a saucepan, hold a flamingo still.

A failure never stops the story: something odd happens instead, and the story goes on. Each scene's
notes say what.

## Size
Wonderland is ruled by size, and size is a condition.
- **Small** (a few inches high): fits through little doors and under tables; can't reach what's
  on them; is easy to miss (attacks against you are worse) and walks at half speed. A puppy is a
  monster; a pool of tears is a sea.
- **Tall** (nine feet and more): reaches anything and hits hard (attacks are better), but nothing
  fits — every task needing care is −2, doors are hopeless, and birds take you for a serpent. (The
−2 for Tall and Sneezing is written on the checks themselves, in the kitchen and at Rule Forty-two:
a condition's penalty reaches area saves in a fight, not a scene's checks.)
- **Neither**: your right size.

Size is shared: the heroes drink, eat and fan together, so the party is always one size, and
growing Small takes Tall off (and the other way round). What changes size: DRINK ME (Small), EAT ME (Tall), the White Rabbit's fan (Small, while you hold
it), the Rabbit's unlabelled bottle (Tall), the pebble-cakes (back from Tall), and the Caterpillar's
mushroom — one side grows, the other shrinks. A hero **holding** the mushroom may nibble it to become
Small, Tall or their right size, at any moment that isn't a fight's middle.

## Composure
Health is **Composure**: how much nonsense a hero can bear. Flying saucepans, a Queen's scream, a
riddle with no answer and a soldier's club all cost it. At 0 a hero is **Muddled**: they sit down
and recite their lessons wrong until someone kind spends a turn talking sense to them (a Manners
test, difficulty 8, restores 1d4), or the scene ends (they come back with 2).

## Fights
Fights are rare and short: card soldiers, a puppy at play, a cook with a frying-pan. Attack with
`attack` (d20 + Pluck against Guard); most things do 1d4 Composure. Nobody in Wonderland dies: a
creature at 0 is Muddled, dropped, scattered or "suppressed".

## Tone
Narrate like the book: gently amused, in short sentences, talking to the players as to clever
children. Take every pun literally. Everyone orders the heroes about. Nothing is ever explained,
but everything has a reason if you look hard enough.
