---
name: The baby
enter:
  - if: "not visited pig-and-pepper"
    then:
      - { condition: Sneezing, to: party, clear: true }
      - reveal: The Bough
      - { move: The Cheshire Cat, to: C5 }
choices:
  - let the little pig trot away into the wood: { goto: pig-and-pepper-let-the-little-pig-trot-away-into-the-wood }
  - take it back to the Duchess: { goto: pig-and-pepper-take-it-back-to-the-duchess }
  - tell the Cat what became of the baby: { goto: pig-and-pepper-tell-the-cat-what-became-of-the-baby }
---
It’s a queer-shaped little creature, holding out its arms and legs like a star-fish, snorting like a
steam-engine. Out in the open air it stops sneezing, and grunts. Its nose turns up, much more like a
snout than a real nose; its eyes get extremely small for a baby. There can be no mistake about it: it
is neither more nor less than a pig.

## GM
Letting the pig go free is what the Duchess remembers, though not tenderly: somebody took the
howling thing off her hands, and in the garden that makes the heroes her friends (`baby-saved`; a
liberty, see campaign.md). The Cheshire Cat, on its bough, asks what became of the
baby.
