---
name: The garden
encounter: the-queens-garden
room: Garden Gate
enter:
  - { condition: Small, to: party, clear: true }
  - if: "not visited the-rabbit-returns"
    then:
      - handout: royal-summons
      - add:
            list: threads
            entry: Find out what happened to the Queen’s tarts before the trial
choices:
  - walk along the rose walk: the-rose-tree
  - straight on to the croquet-ground: the-croquet-ground
---
At last: the beautiful garden, among the bright flower-beds and the cool fountains. You are your right
size again, or near enough.

## GM
From here the heroes can go anywhere in the garden. The procession comes soon after they reach the
rose-tree. The trial starts when Late reaches 8, or when the heroes choose to go.
