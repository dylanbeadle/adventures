---
name: Which way?
encounter: the-rabbits-house
room: The Wood
enter:
  - if: "not alive the-cheshire-cat"
    then:
      - { place: [cheshire-cat], near: party }
choices:
  - to the little house in the clearing: the-footman
  - to the Hatter and the March Hare: the-tea-party
  - back into the wood: the-wood
  - "to the trial, now": the-court-opens
---
A large cat sits on a bough a few yards off, grinning from ear to ear. It looks good-natured; still,
it has very long claws and a great many teeth.

“Would you tell me, please, which way I ought to go from here?”

“That depends a good deal on where you want to get to,” says the Cat. “In THAT direction lives a
Hatter: and in THAT direction lives a March Hare. Visit either you like: they’re both mad.” It flicks an
ear towards a little house in a clearing, from which comes a smell of pepper and a great crash. “We’re
all mad here.”

## GM
This is the hub: the heroes may visit the Duchess’s house and the tea-party in any order, and come
back here (each scene’s last choice returns here). The garden is reached through the door in a tree
at the tea-party. Asked about the tarts, the Cat says only that they went out and came back, like a cat, and
vanishes, beginning with the tail and ending with the grin. Late is the price: watch it.
