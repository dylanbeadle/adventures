---
name: The Queen's Garden
board: square
soundscape: garden
music: calm
mood: table
rooms:
  Garden Gate: { area: M27-R30, doors: [O27 north], revealed: true }
  Rose Walk: { area: A20-AD26 }
  Croquet-Ground: { area: A6-T19, doors: [J19 south] }
  Royal Pavilion: { area: A1-AD5, doors: [J5 south] }
  The Prison: { area: U6-AD11, doors: [U9 west locked], player-name: A Locked Hut }
  The Sea-Shore: { area: U12-AD19, doors: [X19 south], player-name: Down to the Sea }
cast:
  - "alice at N28, if alice-plays"
  - "dodo at O28, if dodo-plays"
  - "bill-the-lizard at P28, if bill-plays"
  - "mouse at Q28, if mouse-plays"
  - "gardener at F22, hidden, as Two"
  - "gardener at G22, hidden, as Five"
  - "gardener at H22, hidden, as Seven"
  - "white-rabbit at M3, hidden"
  - "queen-of-hearts at O3, hidden"
  - "king-of-hearts at P3, hidden"
  - "knave-of-hearts at Q3, hidden"
  - "executioner at L3, hidden"
  - "4 card-soldier in Croquet-Ground, hidden, gm"
  - "card-soldier, reserve"
  - "card-soldier, reserve"
  - "duchess at Y8, hidden"
  - "gryphon at W15, hidden"
  - "mock-turtle at AA16, hidden"
items:
  - 3 flamingo in Croquet-Ground
scenery:
  - rose-tree at G21
  - flower-pot at J23
  - throne at O2
  - throne at P2
---
The loveliest garden: a rose walk where three gardeners paint white roses red, the croquet-ground
with its live flamingoes and hedgehogs, the royal pavilion, a locked hut where the Duchess waits, and
a way down to the sea where a Gryphon sleeps in the sun.

## Garden Gate
At last — the beautiful garden, among the bright flower-beds and the cool fountains.

## Rose Walk
A large rose-tree stands near the entrance. The roses growing on it are white, but three gardeners
are at it, busily painting them red. "Look out now, Five! Don't go splashing paint over me like that!"

### GM
When the Queen shouts, the Knave drops a folded paper in the grass (the verses): Found with Curiosity 12 in the procession, or picked up by the White
Rabbit for the trial if nobody finds it.

## Croquet-Ground
A curious croquet-ground: all ridges and furrows. The balls are live hedgehogs, the mallets live
flamingoes, and the soldiers have to double themselves up and stand on their hands and feet to make
the arches.

## Royal Pavilion
Two thrones of red and gold under a striped awning, and a great many cards waiting to be told what
to do.

## The Prison
A locked hut. From inside, someone sneezes, and then says "and the moral of that is—".

## The Sea-Shore
A Gryphon lies fast asleep in the sun. Further on, on a little ledge of rock, a Mock Turtle sits sad
and lonely, sighing as if his heart would break.
