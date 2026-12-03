---
name: The Mad Tea-Party
board: square
soundscape: garden
music: tavern
mood: table
rooms:
  The Lawn: { area: A21-AD30, revealed: true }
  Tea Table: { area: D10-AD20, doors: [N20 south] }
  The Hare House: { area: H1-W9, doors: [O9 south closed], player-name: A House with Ears }
  Tree with a Door: { area: Y1-AD9, doors: [AB9 south closed to the-long-hall-again] }
cast:
  - "alice at N24, if alice-plays"
  - "dodo at O24, if dodo-plays"
  - "bill-the-lizard at P24, if bill-plays"
  - "mouse at Q24, if mouse-plays"
  - "march-hare at H14, hidden"
  - "dormouse at I14, hidden, conditions [Asleep]"
  - "hatter at J14, hidden"
scenery:
  - "tea-table at H15, size 8x1"
  - "tea-table at P15, size 2x1"
  - arm-chair at R15
  - "teapot at I15, height 0.75"
---
A table set out under a tree in front of the March Hare's house, laid for a great many more than
three; and three crowded together at one corner of it.

## The Lawn
In front of a house whose chimneys are shaped like ears and whose roof is thatched with fur, a long
table under a tree. "No room! No room!"

## Tea Table
The table is a large one, but the March Hare and the Hatter are crowded together at one corner of
it, with a Dormouse fast asleep between them. They are using it as a cushion. Every cup is dirty.
It is six o'clock.

### GM
Whenever the Hatter wants a clean cup, everyone moves one place on: roll `move-one-place`.

## The Hare House
Chimneys like ears, a roof thatched with fur. Inside: hats, all for sale, none of them his.

## Tree with a Door
One of the trees has a door leading right into it. That's very curious. But everything's curious
today.

### GM
The door leads back to the long hall (`the-long-hall-again`), next to the glass table and the little door. It is one way.
