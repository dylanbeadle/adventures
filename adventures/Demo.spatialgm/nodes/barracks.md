---
name: The barracks
room: Barracks
tags: [warren, exploration]
tasks:
  - search the pallets:
      test: { attribute: wits, difficulty: 10 }
      pass: { text: "Under the warm pallet, a small iron key.", if: "not has clues the chest key", add: { list: clues, entry: the chest key } }
      fail: { text: "Straw, bones and fleas. Something stirs in the dark.", roll: wandering-goblins }
choices:
  - back to the guard post: guard-post
---
Straw pallets crowd the floor. It smells of wet dog and old stew. One pallet is still warm.
