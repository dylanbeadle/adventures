---
name: Bill climbs up with his ladder
enter:
  - { adjust: ladder, by: -1, target: Bill the Lizard }
  - if: "not carried"
    then:
      - { set: carried, to: 1 }
      - add:
            list: clues
            entry: The Pigeon saw the Knave carry a covered dish to the Duchess’s house and back
choices:
  - back: the-pigeon
---
Up goes Bill, ladder and all, before she can say serpent, and down again with what she saw: the Knave, a covered dish, the little house in the clearing, there and back.
