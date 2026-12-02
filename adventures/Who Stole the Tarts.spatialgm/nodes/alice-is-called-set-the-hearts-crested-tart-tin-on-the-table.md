---
name: Set the hearts-crested tart-tin on the table
enter:
  - if: "carried and not has record carried"
    then:
      - add: { list: record, entry: carried }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
The Queen’s own tart-tin, from the Duchess’s larder, crusted with pepper. The Knave looks at it and says nothing at all.
