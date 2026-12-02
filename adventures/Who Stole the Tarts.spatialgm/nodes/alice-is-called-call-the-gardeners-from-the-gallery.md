---
name: Call the gardeners from the gallery
enter:
  - if: "not carried"
    then:
      - { set: carried, to: 1 }
      - add: { list: clues, entry: Seven testified that he met the Knave at the kitchen door }
  - if: "carried and not has record carried"
    then:
      - add: { list: record, entry: carried }
      - { adjust: verdict, by: 1 }
  - { adjust: temper, by: -1 }
choices:
  - back: alice-is-called
---
Two, Five and Seven lie flat in a row, so that the court can read them, and Seven tells about the onions and the Knave at the kitchen door.
