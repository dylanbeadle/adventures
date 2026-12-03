---
name: "Sentence first, verdict afterwards!"
enter:
  - { condition: Small, to: party, clear: true }
  - { condition: Tall, to: party }
choices:
  - say Stuff and nonsense! The idea of having the sentence first!:
        if: "verdict >= 3"
        goto: the-truth-will-out
        else:
          - { if: "verdict >= 1 and not party.condition.sentenced", goto: all-pardoned, else: the-pack-flies }
---
“Let the jury consider their verdict,” the King says, for about the twentieth time that day.

“No, no!” says the Queen. “Sentence first—verdict afterwards.”

## GM
Count the **Verdict**: 3 or more, the truth is out; 1 or 2, the King pardons everyone, unless a hero is
still Sentenced (he won’t pardon a sentenced hero, and the pack flies); 0, the pack flies (`the-pack-flies`). Whoever says “Stuff and nonsense!” grows to their full size as they say it.
