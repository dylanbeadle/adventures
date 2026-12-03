---
name: running-the-trial
description: "For the GM — how to run the court (chapters XI–XII): witnesses, Rule Forty-two, the verses, Verdict and Allies, and which ending follows. Use when the trial begins."
license: CC-BY-4.0
---

# Running the trial

The court is absurd whatever is proven: the jury write everything down wrongly, the King says
"Consider your verdict" too early, the Rabbit says "Not yet!". Keep that; it is the book.

1. **Accusation.** The Rabbit blows three blasts and reads `the-accusation`. A Sentenced hero stands
   in the dock (the Gryphon, if a friend, gets it struck out). Temper 3+: two soldiers, one ally fewer.
2. **The Hatter.** If `hatter-ready`, he puts *the tarts came back* on the record (and *she liked them
   best* too, if `time-friend`). If not, a hero may prompt him.
3. **The Cook.** "Shan't." "Pepper, mostly." A hero holding the Cook's list can corner her: *the Cook's hand* goes on the record.
4. **"Alice!"** The party grows Tall. Rule Forty-two first (Who I Am, or argue it: losing raises
   Temper); settled, everyone is back to size. No roll for evidence in hand (Herald's notes, tart-tin),
   allies in the gallery (gardeners, Cat, Duchess, Gryphon), or a player who explains a fact and
   names its source. Otherwise argue it (Nonsense or Manners 12; a failure raises Temper).
   Verdict 2+: the Queen calls her own witness, once. Sentenced heroes plead.
5. **The verses.** The Rabbit reads `the-verses`. The Cook's hand and the last verse can still be
   proven here.
6. **Sentence first.** Verdict 3+: the truth is out; then Allies 3+ and Temper under 5 means nobody
   moves. Verdict 1–2: "You are all pardoned" (not if a hero is still Sentenced). Verdict 0: the pack.

Each fact on the record (the list `record`) adds 1 to Verdict, once: at most 4. Ruling a fact by
hand: add it to `record` first, then Verdict +1. Never raise Verdict without the record entry.

```js
await tools.change_list({ list: "record", action: "add", entry: "returned" });
await tools.counter({ counter: "verdict", by: 1 });
await tools.condition({ target: "party", name: "Tall" });
```
