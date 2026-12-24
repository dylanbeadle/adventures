---
name: The guard post
room: Guard Post
tags: [warren, exploration]
on-event:
  node-entered:
    - { draw: warren-noises }
    - { if: "alarm >= 2 and alive goblin", then: [{ condition: Asleep, to: Goblin, clear: true }, { combat: start }] }
choices:
  - "go west, to the barracks": barracks
  - "go east, to the storeroom": storeroom
  - "go north, to the big door": boss-door
tasks:
  - slip past the guard:
      test: { attribute: dex, difficulty: 13 }
      pass: { text: The goblin snores on. }
      fail: { text: The goblin snaps awake and lunges!, then: [{ adjust: alarm, by: 1 }, { condition: Asleep, to: Goblin, clear: true }, { combat: start }] }
---
A guttering brazier lights an overturned table and a half-eaten rat on a stick.

## GM
The goblin starts Asleep (check the board: if it has no Asleep condition or is down, narrate its current state, never as asleep). If a sneak fails or the guard spots intruders while awake, it attacks at once (initiative). Doors lead west, east and north.
