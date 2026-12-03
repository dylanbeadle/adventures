---
name: The Long Hall
board: square
soundscape: hall
music: mysterious
rooms:
  Rabbit-Hole Landing: { area: M25-R30, doors: [O25 north], revealed: true }
  The Long Hall: { area: C14-AB24, doors: [AB18 east, N14 north closed, E14 north locked, V14 north locked, C17 west locked, C21 west locked, F24 south locked, X24 south locked] }
  Curtain Nook: { area: AC16-AD20, doors: [AD18 east locked to the-queens-garden], player-name: Behind a Low Curtain }
  Pool of Tears: { area: C6-AB13, player-name: A Salt Sea }
  The Bank: { area: C1-AB5, doors: [N5 south], player-name: The Shore }
cast:
  - "alice at N27, if alice-plays"
  - "dodo at O27, if dodo-plays"
  - "bill-the-lizard at P27, if bill-plays"
  - "mouse at Q27, if mouse-plays"
  - "lory at H9, hidden"
  - "duck at V9, hidden"
scenery:
  - "key-on-the-table at O19, height 0.75"
  - "drink-me-bottle at N19, height 0.75"
  - sticks-and-leaves at O29
  - glass-table at O19
  - glass-box at P21
  - lamp at E15
  - lamp at K15
  - lamp at T15
  - lamp at Z15
markers:
  - { note: "The little door, fifteen inches high. Locked; the tiny golden key fits it. Only someone Small fits through.", at: AC18 }
  - handout the-mouses-tale at N3
---
The bottom of the rabbit-hole, the long hall of locked doors, the curtain with the little door
behind it, and — once someone cries — a pool of tears and the shore where the party gets dry.

## Rabbit-Hole Landing
Thump! thump! Down you come upon a heap of sticks and dry leaves, and the fall is over. Ahead, a
long passage; and the White Rabbit, still in sight, hurrying down it.

## The Long Hall
A long, low hall, lit up by a row of lamps hanging from the roof. There are doors all round the
hall, and they are all locked. In the middle stands a little three-legged table, all made of solid
glass.

### GM
On the glass table: a tiny golden key and a bottle labelled DRINK ME (“which certainly was not here
before”). Under it, a little glass box with a cake marked EAT ME. A Small hero can't reach the table top.

## Curtain Nook
Behind a low curtain is a little door about fifteen inches high. Through the keyhole: the loveliest
garden you ever saw — bright flowers, cool fountains.

### GM
The door leads to the Queen's garden (`the-queens-garden`). To go through, a hero needs the key and
to be Small.

## Pool of Tears
Salt water, four inches deep — or, if you are Small, a sea. Something is splashing about a little
way off: a Duck, a Lory, and several other curious creatures.

## The Bank
A queer-looking party on the bank: birds with draggled feathers, animals with their fur clinging
close to them, all dripping wet, cross, and uncomfortable.
