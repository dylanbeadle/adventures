---
name: Look up at the grin over the court
enter:
  - if: "not motive"
    then:
      - { set: motive, to: 1 }
      - add: { list: clues, entry: The Cheshire Cat says the Queen liked the peppered tarts best }
  - if: "motive and not has record motive"
    then:
      - add: { list: record, entry: motive }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
A grin appears over the throne. A cat may look at a queen, says the Cat, and a queen may look at a tart, and like it better than her own. I was on the hearth. The grin fades. The jury write down CAT.
