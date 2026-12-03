---
name: The truth will out
enter:
  - if: "not visited the-truth-will-out"
    then:
      - { condition: Sentenced, to: The Knave of Hearts, clear: true }
      - { condition: Sentenced, to: party, clear: true }
outcomes:
  - the tarts came back: { if: "has record returned", once: true, goto: the-truth-will-out-the-tarts-came-back }
  - the Knave carried them: { if: "has record carried", once: true, goto: the-truth-will-out-the-knave-carried-them }
  - the Cook wrote the verses: { if: "has record hand", once: true, goto: the-truth-will-out-the-cook-wrote-the-verses }
  - she liked them best: { if: "has record motive", once: true, goto: the-truth-will-out-she-liked-them-best }
tasks:
  - whisper to the Knave:
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "I can’t swim, he says, which is no answer; but he looks at the Queen, and then at the gallery, and nods. Somebody at the back stands up."
          adjust: allies
          by: 1
        fail: { text: He bows and smiles and says nothing. He looks like any other card. }
choices:
  - say Who cares for you? You’re nothing but a pack of cards!: { if: "allies >= 3 and temper < 5", goto: nobody-moves, else: the-pack-rises }
---
“Hold your tongue!” says the Queen, turning purple. It’s too late: the jury read back their slates,
one fact at a time. The King looks at his wife; the Knave’s chains fall off; the whole court looks at
the tarts.

“Off with her head!” the Queen shouts at the top of her voice.

## GM
Before reading the slates, let the players tell the whole story in their own words; then confirm
each fact on the record (the outcomes). Now the allies matter. With three or more (the gardeners, the Cat, the Duchess, the Gryphon, the
Hatter) standing with the heroes, nobody moves, unless the Queen’s temper is at its worst (5), in which
case the soldiers obey her anyway. With fewer allies, the soldiers obey.
