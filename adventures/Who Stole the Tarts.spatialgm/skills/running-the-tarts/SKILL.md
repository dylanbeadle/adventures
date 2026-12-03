---
name: running-the-tarts
description: "For the GM — the secret of the tarts, the four facts and where each is found, and the Late and Temper clocks. Use from the first scene until the trial."
license: CC-BY-4.0
---

# Running the tarts

**The secret.** The Queen liked the Cook's peppered tarts best. She had the Knave carry hers to the
Cook and back; the Cook wrote the unsigned verses. Nothing was stolen.

**Four facts** (flags). Never tell them; let the heroes find them:
1. `returned` — the Herald's notes, the Dormouse asleep, the tarts on the court's table, the Hatter.
2. `carried` — the Pigeon, the Frog-Footman, the tart-tin in the larder, Seven the gardener.
3. `hand` — the Cook's list beside the verses: the Duchess, the Mock Turtle, or at court.
4. `motive` — the Duchess, the King (after the Cat's head), the Hatter, the last verse read aright.

**Clocks.**
1. Late (0–8) rises the first time each place is entered, and on some failures. Say it aloud ("the
   Rabbit's watch says…"). At 8 the trial interrupts. Peace with Time −2; the riddle −1; the Gryphon −1.
2. Temper (0–5) rises with rudeness and good croquet. At 3 soldiers close in (and at court cost an
   ally); at 5 the party is Sentenced. A sentence left standing blocks the King's pardon at the end.
3. Allies (0–5): saved witnesses. Three or more and, at the end, nobody moves.

**Pacing.** One beat of read-aloud, then ask "What do you do?". Failure moves the story on (the
scenes say how). If the table stalls, draw `wonderland-whims` or roll the oracle's `whim`.

```js
await tools.counter({ counter: "late", by: 1 });
await tools.counter({ counter: "carried", by: 1 });   // a fact found outside the written tasks
```
