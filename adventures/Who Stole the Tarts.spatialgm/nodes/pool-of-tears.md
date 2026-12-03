---
name: The pool of tears
room: Pool of Tears
enter:
  - if: "not visited pool-of-tears"
    then:
      - { adjust: late, by: 1 }
  - { door: N14, to: open }
  - remove: white-rabbit
choices:
  - swim to the shore: caucus-race
tasks:
  - "speak to the creatures politely, and don’t mention cats":
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "The Duck and the Lory paddle over. Let us all get to the shore, they say, and then we’ll get dry."
        fail:
          text: "Somebody mentions Dinah. There is a remarkable commotion, and everyone swims for the shore at once."
          damage: 1
          to: party
---
Splash! Up to your chins in salt water: the pool of tears. It is getting quite crowded with the birds
and animals that have fallen into it: a Duck and a Lory, an Eaglet, and several other curious
creatures.

## GM
The Mouse (a hero) may be offended on principle; that’s for its player to enjoy. Anyone Small swims;
anyone Tall paddles. Late has already gone up by 1.
