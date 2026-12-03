---
# This table has the same name as the oracle's event-focus, so in this campaign it replaces it:
# random events happen in the warren's own way.
name: Event focus (the warren)
roll: d10
rows:
  1-2: { text: A goblin patrol passes nearby, then: { adjust: alarm, by: 1 } }
  3-4: { text: The boss shouts for someone, then: { draw: warren-noises } }
  5-6: { text: Someone acts, then: { pick: characters } }
  7-8: Something new → @action @subject
  9: { text: A torch sputters, then: { adjust: torches, by: -1 } }
  10: { text: A thread moves, then: { pick: threads } }
license: CC0-1.0
author: Spatial GM
---
Roll when the oracle calls for a random event while the heroes are inside the warren.
