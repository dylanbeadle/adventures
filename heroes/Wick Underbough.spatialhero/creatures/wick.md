---
name: Wick Underbough
max-value: { health: 18, daggers: 4 }
color: green
side: player 3
model: media/wick.usdz
attributes: { str: 0, dex: 3, wits: 1, armour: 12, ancestry: Human, class: Thief, level: 1 }
actions:
  Dagger: { attack: d20 + dex, damage: d4 + dex }
  Thrown Dagger: { attack: d20 + dex, damage: d4 + dex, range: 20/60 }
---
Strikes hardest at a foe who hasn't seen him, or who is busy with someone else. Each throw spends a dagger.
