---
name: The Court
board: square
soundscape: court
music: threatening
mood: candlelight
rooms:
  The Gallery: { area: A25-AD30, doors: [O25 north], revealed: true }
  Court Floor: { area: E10-Z24, revealed: true }
  Throne Dais: { area: J2-U9, doors: [O9 south], revealed: true }
  Jury Box: { area: A10-D20, doors: [D15 east], revealed: true }
  Witness Box: { area: AA10-AD16, doors: [AA13 west] }
cast:
  - "alice at M27, if alice-plays"
  - "dodo at N27, if dodo-plays"
  - "mouse at P27, if mouse-plays"
  - "bill-the-lizard at B12, if bill-plays"
  - king-of-hearts at O5
  - queen-of-hearts at P5
  - white-rabbit at L8
  - executioner at T8
  - "knave-of-hearts at O13, conditions [Sentenced]"
  - "card-soldier at N13, gm"
  - "card-soldier at P13, gm"
  - 5 juror in Jury Box
  - "hatter at AB12, hidden"
  - march-hare at G27
  - dormouse at H27
  - "gardener at S27, as Two, if gardeners"
  - "gardener at T27, as Five, if gardeners"
  - "gardener at U27, as Seven, if gardeners"
  - "duchess at W27, if duchess-friend"
  - "cheshire-cat at Y11, if cat-friend"
  - "gryphon at K27, if gryphon-ride"
  - "mock-turtle at J27, if gryphon-ride"
scenery:
  - throne at O3
  - throne at P3
  - tarts-table at O17
  - jury-bench at B11
items:
  - "the-tarts at O17, height 0.75"
markers:
  - handout the-accusation at L7
  - handout rule-forty-two at O6
---
The court of justice: the King and Queen on their throne, the Knave in chains between two soldiers,
twelve jurors with slates, the White Rabbit with his trumpet — and in the very middle, a table with a
large dish of tarts upon it.

## The Gallery
A great crowd: all sorts of little birds and beasts, as well as the whole pack of cards.

### GM
Who else is here depends on what the heroes did: the gardeners, the Duchess, the Cheshire Cat, the
Gryphon and the Mock Turtle each stand in the gallery only if their flag is on.

## Court Floor
In the very middle of the court is a table, with a large dish of tarts upon it. They look so good.
The Knave stands before the throne, in chains, with a soldier on each side to guard him.

## Throne Dais
The King and Queen of Hearts on their throne. The King wears his crown over his judge's wig; he does
not look at all comfortable.

## Jury Box
Twelve creatures — some animals, some birds — writing very busily on slates, putting down their names
for fear they should forget them before the end of the trial.

## Witness Box
The witness box. Whoever stands in it shifts from one foot to the other and looks uneasily at the
Queen.
