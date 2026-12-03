---
name: The Duchess's House
board: square
soundscape: kitchen
music: threatening
rooms:
  The Clearing: { area: A20-AD30, revealed: true }
  Kitchen: { area: H6-W19, doors: [O19 south closed] }
  Larder: { area: X6-AD13, doors: [X10 west closed] }
  The Bough: { area: A1-G10, player-name: A Branch Overhead }
cast:
  - "alice at N25, if alice-plays"
  - "dodo at O25, if dodo-plays"
  - "bill-the-lizard at P25, if bill-plays"
  - "mouse at Q25, if mouse-plays"
  - frog-footman at O21
  - "duchess at O12, hidden, if not visited pig-and-pepper"
  - "cook at K9, hidden"
  - "baby at P12, hidden, if not visited pig-and-pepper"
  - "cheshire-cat at L7, hidden"
scenery:
  - "tart-tin-on-the-shelf at AB9, if not tin-taken"
  - "cooks-list-on-the-nail at Y12, if not list-taken"
  - hearth at K6
  - cauldron at K8
  - broken-crockery at R10
  - broken-crockery at S15
  - broken-crockery at M17
  - pepper-sack at Z8
---
A little house about four feet high in an open place in the wood. Outside, a footman staring at the
sky. Inside, a kitchen full of smoke and pepper, a howling baby, a cook who throws things, and a cat
that grins.

## The Clearing
An open place, and a little house in it about four feet high. A footman in livery, with a face like
a frog, sits on the ground by the door, staring stupidly up into the sky. From inside: howling,
sneezing, and every now and then a great crash.

## Kitchen
A large kitchen, full of smoke from one end to the other. The Duchess sits on a three-legged stool in
the middle, nursing a baby; the cook leans over the fire, stirring a cauldron of soup. A large cat
sits on the hearth, grinning from ear to ear. There's certainly too much pepper.

### GM
Everyone who comes in starts Sneezing. Every so often the cook throws something (her Saucepan
action). The larder door is behind the cook.

## Larder
Shelves of pepper, and more pepper, and a sack of pepper. On a shelf among the cook's pans, a
tart-tin that doesn't look like the others; on a nail, a list in a queer, cramped hand.

## The Bough
A branch overhead. Sometimes there's a cat on it; sometimes only a grin.
