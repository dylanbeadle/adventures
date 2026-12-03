---
name: The Mouse tells the court the driest thing it knows
enter:
  - { adjust: history, by: -1, target: The Mouse }
  - { adjust: temper, by: -1 }
  - if: "returned and not has record returned"
    then:
      - add: { list: record, entry: returned }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
Ahem! says the Mouse. William the Conqueror, whose cause was favoured by the pope, was soon submitted to by the English; and the tarts, whose cause was favoured by nobody, came back. The court is so dry and so bored that it writes it down just to make the Mouse stop.
