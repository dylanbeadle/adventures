---
name: The pack rises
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
    - goto: the-knave-goes-free
outcomes:
  - the heroes are overwhelmed: { if: "not alive party", once: true, goto: the-knave-goes-free }
---
The soldiers move. The whole pack rises into the air and comes flying down upon you, clubs and
diamonds and hearts, and you beat them off, half in fright and half in anger.

## GM
A short scramble: the soldiers’ clubs do 1d4; a card at 0 falls flat (more cards come if the Queen’s
temper is 3 or more). Let each hero who knocks one flat say one last line to the Queen. Whatever
happens, it ends in waking; but the truth was told, and the Knave is free.
