---
name: Stretch your long neck up to the nest
enter:
  - { damage: 1, to: party }
  - if: "not carried"
    then:
      - { set: carried, to: 1 }
      - add:
            list: clues
            entry: The Pigeon saw the Knave carry a covered dish to the Duchess’s house and back
choices:
  - back: the-pigeon
---
Serpent! she screams, beating at your face; and in between the beating, everything she has seen from up here comes out in a rush: the Knave, a covered dish, the little house in the clearing, there and back.
