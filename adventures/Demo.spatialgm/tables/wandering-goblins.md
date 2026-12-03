---
name: Wandering goblins
roll: 2d6
rows:
  2-4: { text: A goblin stumbles on the heroes, then: { place: [goblin], near: party } }
  5-9: "Nothing comes. Somewhere, a pot clatters."
  10-11: { text: Two goblins argue about dinner nearby, then: { adjust: alarm, by: 1 } }
  12: { text: The archer is on patrol, then: { place: [goblin-archer], near: party, hidden: true } }
license: CC0-1.0
author: Spatial GM
---
Roll when the heroes rest, make noise, or wait too long in one place.
