---
name: Bill reads his slate to the jury
enter:
  - { adjust: ladder, by: -1, target: Bill the Lizard }
  - if: "returned and not has record returned"
    then:
      - add: { list: record, entry: returned }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
Bill climbs on the bench and reads his slate aloud: TARTS. GONE. BACK. PEPPER. It is the only slate in the box that is right.
