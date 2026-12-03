---
name: Off with their heads!
when: global-tracker-full temper
if: "not visited the-court-opens"
interrupt: true
once: false
enter:
  - { condition: Sentenced, to: party }
choices:
  - "say Nonsense, very loudly and decidedly":
        goto: off-with-their-heads-say-nonsense-very-loudly-and-decidedly
  - the Dodo moves that the sentence be adjourned: { if: "the-dodo.tracker.long_words >= 1", goto: off-with-their-heads-the-dodo-moves-that-the-sentence-be-adjourn }
  - appeal to the King: { goto: off-with-their-heads-appeal-to-the-king }
---
“Off with her head!” the Queen screams, crimson with fury; and this time she means all of you. The
soldiers stop being arches and take hold.

## GM
“Off with THEIR heads”: the whole party is **Sentenced** together (the plural is the Queen’s). “Nonsense!” costs nothing but leaves the sentence;
the King’s pardon lifts it but costs time. A sentence still standing at court matters: the King won’t
pardon a sentenced hero, so Verdict 1–2 then ends with the pack flying (`sentence-first`). The
Gryphon can lift it on the sea-shore; a hero can plead at court. Nobody is ever beheaded.
