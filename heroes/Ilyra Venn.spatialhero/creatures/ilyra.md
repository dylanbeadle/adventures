---
name: Ilyra Venn
max-value: { health: 14, spell_slots: 3 }
color: purple
side: player 2
model: media/ilyra.usdz
attributes: { str: -1, dex: 1, wits: 3, armour: 10, ancestry: Human, class: Mage, level: 1 }
actions:
  Staff: { attack: d20 + str, damage: d6 + str }
  Fire Bolt: { attack: d20 + wits, damage: d10, range: 120 }
---
A spell slot buys one big spell (Burning Hands, Sleep, Shield). Fire Bolt costs nothing.
