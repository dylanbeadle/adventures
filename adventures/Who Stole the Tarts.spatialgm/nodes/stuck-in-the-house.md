---
name: Stuck in the house
room: Front Garden
choices:
  - shout that you’ll set Dinah at them: { goto: stuck-in-the-house-shout-that-you-ll-set-dinah-at-them }
  - Bill brings a pebble-cake down the chimney: { if: "bill-the-lizard.tracker.ladder >= 1", goto: stuck-in-the-house-bill-brings-a-pebble-cake-down-the-chimney }
  - eat a pebble-cake: { goto: stuck-in-the-house-eat-a-pebble-cake }
tasks:
  - Bill goes down the chimney:
        test: { attribute: pluck, difficulty: 12 }
        pass:
          text: "Bill scrambles down the chimney and finds a giant foot, and a giant friend. He climbs out again with a pebble-cake for everyone."
        fail:
          text: "Something comes at Bill like a Jack-in-the-box, and up he goes like a sky-rocket! There goes Bill!"
          damage: 1
          to: party
---
It goes on growing: head against the ceiling, then kneeling, then lying down with one elbow against
the door, one arm out of the window and one foot up the chimney. “Now I can do no more, whatever
happens.” Outside, the Rabbit: “Now tell me, Pat, what’s that in the window?” “Sure, it’s an arm, yer
honour!” Then ladders. “Here, Bill! the master says you’re to go down the chimney!”

## GM
If Bill is a hero, this is his scene: let his player choose to go down the chimney (his Ladder knack
works too). The servants threaten to burn the house down; Dinah’s name stops them. Any pebble-cake
makes the Tall hero their right size again.
