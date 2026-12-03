---
name: The wood
room: The Wood
enter:
  - if: "not visited the-wood"
    then:
      - if: "not visited the-wood"
        then:
          - { adjust: late, by: 1 }
on-event:
  room-entered Mushroom Glade:
    - goto: the-caterpillar
  room-entered The Highest Tree:
    - goto: the-pigeon
choices:
  - follow the path to the great mushroom: the-caterpillar
  - climb to the top of the highest tree: the-pigeon
  - ask which way to go from here: the-crossroads
  - dodge behind the great thistle: { if: "party.condition.small", goto: the-wood-dodge-behind-the-great-thistle }
tasks:
  - play with the enormous puppy:
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "You hold out a stick. It jumps into the air with a yelp of delight, and charges and charges until it lies down panting with its tongue out. What a dear little puppy it was!"
        fail: { text: It is very like having a game of play with a cart-horse. You are bowled over twice., damage: 1, to: party }
---
A thick wood. A little sharp bark just over your heads: an enormous puppy is looking down with large
round eyes, feebly stretching out one paw. To anyone Small, it is as big as a cart-horse.

## GM
The puppy only wants to play; anyone Small is in danger of being trampled. A fight works too (it
treats it as a game). Then the heroes choose: the mushroom (and the Caterpillar’s gifts), the
Pigeon’s tree (a fact, and more time), or straight on.
