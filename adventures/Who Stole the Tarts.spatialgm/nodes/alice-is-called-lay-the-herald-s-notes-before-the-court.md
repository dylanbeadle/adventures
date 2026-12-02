---
name: Lay the Herald’s notes before the court
enter:
  - if: "returned and not has record returned"
    then:
      - add: { list: record, entry: returned }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
The White Rabbit goes pink to the tips of his ears as his own notes are read out: the tarts were back on the pantry shelf the next morning. The jury write down PANTRY.
