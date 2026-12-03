---
name: Who stole the tarts?
encounter: the-court
room: Court Floor
enter:
  - if: "not visited the-court-opens"
    then:
      - cutscene: the-trial-begins
      - handout: the-accusation
outcomes:
  - a sentenced hero stands in the dock: { if: "party.condition.sentenced and not gryphon-ride", once: true, goto: the-court-opens-a-sentenced-hero-stands-in-the-dock }
  - the Gryphon speaks for a sentenced hero: { if: "party.condition.sentenced and gryphon-ride", once: true, goto: the-court-opens-the-gryphon-speaks-for-a-sentenced-hero }
  - the Queen is already furious: { if: "temper >= 3", once: true, goto: the-court-opens-the-queen-is-already-furious }
choices:
  - "consider your verdict, says the King":
        goto: the-court-opens-consider-your-verdict-says-the-king
tasks:
  - look closely at the tarts on the table:
        once: true
        test: { attribute: curiosity, difficulty: 12 }
        pass:
          text: "Stolen tarts, sitting on the table in the middle of the court, and they smell, faintly but certainly, of pepper. The juror nearest them sneezes."
          then:
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add:
                      list: clues
                      entry: "The stolen tarts are on the court’s table, and they smell of pepper"
        fail:
          text: They look so good. You wish they’d get the trial done and hand round the refreshments.
          add:
            list: threads
            entry: "Someone near the tarts sneezed; smell them again, or ask the Cook"
---
The King and Queen of Hearts are seated on their throne, with a great crowd assembled about them. The
Knave stands before them in chains. Near the King is the White Rabbit, with a trumpet in one hand and a
scroll of parchment in the other. In the very middle of the court is a table, with a large dish of
tarts upon it.

“Herald, read the accusation!” The White Rabbit blows three blasts on the trumpet.

## GM
Bill the Lizard is in the jury-box (he was summoned); his player plays a juror and a hero at once.
His slate-pencil squeaks; if anyone takes it away, he writes with one finger for the rest of the
day, which leaves no mark. The jurors write down everything, wrongly. Read the accusation (handout). Then the witnesses: the Hatter,
the Cook, and then, “Alice!”, the heroes.
