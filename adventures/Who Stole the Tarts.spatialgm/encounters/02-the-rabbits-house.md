---
name: The White Rabbit's House
board: square
soundscape: wood
music: calm
rooms:
  The Lane: { area: A24-AD30, revealed: true }
  Front Garden: { area: J17-U23, doors: [N23 south] }
  Tidy Room: { area: L10-S16, doors: [O16 south closed], player-name: The Little House }
  The Wood: { area: A1-I23, doors: [I20 east, E23 south] }
  Mushroom Glade: { area: J1-U9, doors: [J5 west] }
  The Highest Tree: { area: V1-AD15, doors: [V5 west] }
cast:
  - "alice at N27, if alice-plays"
  - "dodo at O27, if dodo-plays"
  - "bill-the-lizard at P27, if bill-plays"
  - "mouse at Q27, if mouse-plays"
  - "white-rabbit at T26, if not visited the-wood"
  - "pat at R20, hidden"
  - "puppy at E12, hidden"
  - "caterpillar at P5, hidden"
  - "pigeon at Z5, hidden"
scenery:
  - cucumber-frame at K18
  - cucumber-frame at L18
  - cucumber-frame at M18
  - ladder at T18
  - thistle at C9
  - great-mushroom at O5
  - tall-tree at Y4
markers:
  - handout heralds-notes at R14
  - { note: "If anyone is Tall in the house: the servants bring ladders, and Bill's to go down the chimney.", at: S17 }
---
A neat little house with a brass plate — W. RABBIT — a garden of cucumber-frames, and behind it a
thick wood: a puppy, a great mushroom, and the highest tree, with a pigeon at the top.

## The Lane
A lane between hedges. Ahead, a neat little house with a bright brass plate on the door: W. RABBIT.

## Front Garden
Cucumber-frames in rows, and someone digging between them. "Digging for apples, yer honour!"

## Tidy Room
A tidy little room with a table in the window. On it, a fan and two or three pairs of tiny white kid
gloves; by the looking-glass, a little bottle with no label at all.

### GM
The Herald's notes are on the desk (marker R14). The unlabelled bottle makes whoever drinks it Tall —
too Tall for the room.

## The Wood
A thick wood, all buttercups and blades of grass taller than you, if you are Small. Somewhere, a
sharp little bark.

## Mushroom Glade
A large mushroom, about the same height as Alice. On the top, with its arms folded, a large blue
caterpillar is quietly smoking a long hookah, taking not the smallest notice of anyone.

## The Highest Tree
The highest tree in the wood. At the top, a nest, and a pigeon who hasn't had a wink of sleep these
three weeks.
