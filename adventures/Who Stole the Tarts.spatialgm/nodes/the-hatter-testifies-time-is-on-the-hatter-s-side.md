---
name: Time is on the Hatter’s side
enter:
  - if: "motive and not has record motive"
    then:
      - add: { list: record, entry: motive }
      - { adjust: verdict, by: 1 }
choices:
  - back: the-hatter-testifies
---
And because Time is on speaking terms with him again, the Hatter remembers the concert to the minute: the peppered tarts, the Queen whispering to the Duchess that they were the best she ever had. The jury write down BEST.
