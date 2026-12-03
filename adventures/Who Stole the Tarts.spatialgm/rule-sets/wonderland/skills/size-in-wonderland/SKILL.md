---
name: size-in-wonderland
description: "How size works with the Wonderland rule set — Small, Tall, what changes them, and what each lets a hero do. Use whenever a hero eats, drinks, fans themselves or nibbles the mushroom."
license: CC-BY-4.0
---

# Size in Wonderland

Size is a condition. A hero is Small, Tall, or neither (their right size).

1. **Small** (a few inches): fits through little doors and under tables; can't reach what's on
   them; attacks against them are worse; half speed. A puppy is a monster; a pool is a sea.
2. **Tall** (nine feet and more): reaches anything; attacks are better; every task needing care is
   −2; no door fits; birds take them for a serpent.
3. **What changes size:** DRINK ME → Small. EAT ME → Tall. The Rabbit's fan → Small while held. The
   unlabelled bottle → Tall. A pebble-cake → back from Tall. The mushroom (held; one nibble) → Small,
   Tall or right size, at any calm moment.
4. Only one of Small and Tall at a time: setting one takes the other off.

```js
await tools.condition({ target: "party", name: "Small" });
await tools.condition({ target: "party", name: "Tall", on: false });
```
