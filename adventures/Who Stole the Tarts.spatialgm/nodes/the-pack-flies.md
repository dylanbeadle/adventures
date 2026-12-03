---
name: The pack flies
enter:
  - hide: Juror 1
  - hide: Juror 2
  - hide: Juror 3
  - hide: Juror 4
  - hide: Juror 5
  - hide: The Executioner
  - hide: The King of Hearts
  - hide: The White Rabbit
  - hide: The Hatter
  - hide: The March Hare
  - hide: The Dormouse
  - hide: The Cook
  - hide: Two
  - hide: Five
  - hide: Seven
  - hide: The Duchess
  - hide: The Cheshire Cat
  - hide: The Gryphon
  - hide: The Mock Turtle
  - { place: [2 card-soldier], near: party }
  - if: "temper >= 3"
    then:
      - { place: [2 card-soldier], near: party }
  - combat: start
on-event:
  combat-end:
    - goto: wake-on-the-bank
outcomes:
  - the heroes are overwhelmed: { if: "not alive party", once: true, goto: wake-on-the-bank }
---
“Off with their heads!” The Knave’s, and yours. Nobody stops her. The soldiers come for you, and then
the whole pack rises up into the air and comes flying down upon you.

## GM
Too little evidence reached the record, or the King would not pardon a sentenced hero. A short
scramble, and then waking.
