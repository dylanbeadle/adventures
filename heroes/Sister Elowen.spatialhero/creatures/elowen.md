---
name: Sister Elowen
max-value: { health: 20, spell_slots: 2 }
color: gold
side: player 4
model: media/elowen.usdz
attributes: { str: 1, dex: 0, wits: 2, armour: 16, ancestry: Human, class: Cleric, level: 1 }
actions:
  Mace: { attack: d20 + str, damage: d6 + str }
---
A spell slot buys a prayer: Cure Wounds (d8 + wits HP to someone she touches) or Bless.
