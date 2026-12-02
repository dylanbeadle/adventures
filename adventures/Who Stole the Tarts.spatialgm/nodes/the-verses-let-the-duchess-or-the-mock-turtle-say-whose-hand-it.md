---
name: Let the Duchess or the Mock Turtle say whose hand it is
enter:
  - if: "hand and not has record hand"
    then:
      - add: { list: record, entry: hand }
      - { adjust: verdict, by: 1 }
choices:
  - back: the-verses
---
It’s Cook’s hand! says somebody in the gallery, loudly, and everyone who matters agrees.
