---
name: Call the Gryphon and the Mock Turtle
enter:
  - if: "not hand"
    then:
      - { set: hand, to: 1 }
      - add:
            list: clues
            entry: "The Mock Turtle, who learned Reeling and Writhing, knows the Cook’s cramped hand"
  - if: "hand and not has record hand"
    then:
      - add: { list: record, entry: hand }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
Mystery, ancient and modern, sobs the Mock Turtle, who learned Reeling and Writhing and knows a hand when he sees one. The same hand. Hjckrrh! says the Gryphon, which the jury write down.
