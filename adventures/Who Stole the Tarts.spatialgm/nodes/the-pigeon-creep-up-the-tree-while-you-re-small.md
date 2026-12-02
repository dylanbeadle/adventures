---
name: Creep up the tree while you’re Small
enter:
  - if: "not carried"
    then:
      - { set: carried, to: 1 }
      - add:
            list: clues
            entry: The Pigeon saw the Knave carry a covered dish to the Duchess’s house and back
    else:
      - { heal: 2, to: party }
choices:
  - back: the-pigeon
---
Too small to be a serpent, you creep up unnoticed and hear her muttering to her eggs: the Knave, on a summer day, with a covered dish, to the little house in the clearing and back.
