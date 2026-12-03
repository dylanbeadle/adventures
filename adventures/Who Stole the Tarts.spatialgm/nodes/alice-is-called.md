---
name: Alice’s evidence
enter:
  - if: "not visited alice-is-called"
    then:
      - { condition: Small, to: party, clear: true }
      - { condition: Tall, to: party }
outcomes:
  - the King reads Rule Forty-two: { if: "not rule42", once: true, goto: alice-is-called-the-king-reads-rule-forty-two }
  - "a player explains how the tarts came back, and who saw it":
        if: "rule42 and returned and not has record returned"
        then:
          - if: "returned and not has record returned"
            then:
              - add: { list: record, entry: returned }
              - { adjust: verdict, by: 1 }
  - "a player explains who carried them, and who saw it":
        if: "rule42 and carried and not has record carried"
        then:
          - if: "carried and not has record carried"
            then:
              - add: { list: record, entry: carried }
              - { adjust: verdict, by: 1 }
  - "a player explains whose hand wrote the verses, and how they know":
        if: "rule42 and hand and not has record hand"
        then:
          - if: "hand and not has record hand"
            then:
              - add: { list: record, entry: hand }
              - { adjust: verdict, by: 1 }
  - the Queen calls her own witness: { if: "verdict >= 2 and has record carried", once: true, goto: the-queens-witness }
  - "a player explains why she wanted them back, and who said so":
        if: "rule42 and motive and not has record motive"
        then:
          - if: "motive and not has record motive"
            then:
              - add: { list: record, entry: motive }
              - { adjust: verdict, by: 1 }
choices:
  - call the gardeners from the gallery: { if: "rule42 and gardeners and not has record carried", once: true, goto: alice-is-called-call-the-gardeners-from-the-gallery }
  - look up at the grin over the court: { if: "rule42 and cat-friend and not has record motive", goto: alice-is-called-look-up-at-the-grin-over-the-court }
  - Bill reads his slate to the jury: { if: "rule42 and returned and not has record returned and bill-the-lizard.tracker.ladder >= 1", goto: alice-is-called-bill-reads-his-slate-to-the-jury }
  - the Dodo calms the court with a very long word: { if: "rule42 and the-dodo.tracker.long_words >= 1 and temper >= 1", goto: alice-is-called-the-dodo-calms-the-court-with-a-very-long-word }
  - call the Duchess from the gallery: { if: "rule42 and duchess-friend and motive and not has record motive", goto: alice-is-called-call-the-duchess-from-the-gallery }
  - call the Gryphon and the Mock Turtle: { if: "rule42 and gryphon-ride and not has record hand", goto: alice-is-called-call-the-gryphon-and-the-mock-turtle }
  - lay the Herald’s notes before the court: { if: "rule42 and returned and holding heralds-notes and not has record returned", goto: alice-is-called-lay-the-herald-s-notes-before-the-court }
  - set the hearts-crested tart-tin on the table: { if: "rule42 and carried and holding tart-tin and not has record carried", goto: alice-is-called-set-the-hearts-crested-tart-tin-on-the-table }
  - the Mouse tells the court the driest thing it knows: { if: "rule42 and the-mouse.tracker.history >= 1 and returned", once: true, goto: alice-is-called-the-mouse-tells-the-court-the-driest-thing-it-kn }
  - there’s more evidence to come yet: { if: "rule42", goto: the-verses }
tasks:
  - show that the tarts came back:
        if: "rule42 and returned and not has record returned"
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "The tarts went away and came back, and here they are on the table, smelling of pepper. The jury write it down, nearly right."
          then:
            - if: "returned and not has record returned"
              then:
                - add: { list: record, entry: returned }
                - { adjust: verdict, by: 1 }
        fail:
          text: "The jury write down NOTHING, then cross it out. The Queen glares. Someone else may try."
          adjust: temper
          by: 1
  - show that the Knave carried them to the Duchess’s kitchen:
        if: "rule42 and carried and not has record carried"
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "There and back, under a cloth, to the little house in the clearing. The Knave bows and says nothing, which the jury take as yes."
          then:
            - if: "carried and not has record carried"
              then:
                - add: { list: record, entry: carried }
                - { adjust: verdict, by: 1 }
        fail:
          text: "The King says Consider your verdict, and nobody hears the rest. The Queen glares. Someone else may try."
          adjust: temper
          by: 1
  - show that the verses are in the Cook’s hand:
        if: "rule42 and hand and not has record hand"
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "The Cook writes everything in rhyme, and so did whoever wrote these. The jury write down RHYME."
          then:
            - if: "hand and not has record hand"
              then:
                - add: { list: record, entry: hand }
                - { adjust: verdict, by: 1 }
        fail:
          text: "The jury write down COOK, then HAND, then add them up. The Queen glares. Someone else may try."
          adjust: temper
          by: 1
  - show that the Queen liked the peppered ones best:
        if: "rule42 and motive and not has record motive"
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: You say it as politely as such a thing can be said. The King looks at his wife. The jury write down BEST.
          then:
            - if: "motive and not has record motive"
              then:
                - add: { list: record, entry: motive }
                - { adjust: verdict, by: 1 }
        fail:
          text: "You say it as rudely as such a thing can be said. The Queen turns purple. Someone else may try, more politely."
          adjust: temper
          by: 1
  - argue with Rule Forty-two:
        if: "not rule42"
        once: true
        test: { attribute: nonsense, difficulty: 12, modifier: -2 }
        pass:
          text: "It’s the oldest rule in the book, says the King. Then it ought to be Number One. The King turns pale and shuts his note-book hastily, and you shrink back to a sensible size from sheer relief."
          then:
            - { set: rule42, to: 1 }
            - { condition: Tall, to: party, clear: true }
        fail:
          text: "The King wins the argument. The tallest hero is sent to stand in the doorway, and the Queen looks very pleased about it."
          then:
            - { set: rule42, to: 1 }
            - { condition: Tall, to: party, clear: true }
            - handout: rule-forty-two
            - { adjust: temper, by: 1 }
  - "remember who you are, and say so":
        if: "holding who-i-am and not rule42"
        once: true
        test: { attribute: manners, difficulty: 8 }
        pass:
          text: "Who are YOU? And you know. The King looks at his note-book, and looks at you, and lets Rule Forty-two go."
          then:
            - { set: rule42, to: 1 }
            - { condition: Tall, to: party, clear: true }
        fail:
          text: "You know who you are, and say so. The King writes it down, and lets Rule Forty-two go all the same."
          then:
            - { set: rule42, to: 1 }
            - { condition: Tall, to: party, clear: true }
  - plead your own sentence:
        if: "party.condition.sentenced"
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "I’m not a mile high, and I’m not a criminal, and you invented that rule just now. The King, quite flustered, crosses out the sentence."
          condition: Sentenced
          to: party
          clear: true
        fail: { text: The King says the matter will be considered with the verdict. The sentence stands. }
---
“Here!” cries the one called, quite forgetting how large they’ve grown in the last few minutes, and
jumps up in such a hurry that the jury-box tips over and all the jurymen land on the heads of the crowd
below. (Bill, inevitably, goes back in head downwards.)

“What do you know about this business?” says the King. “Rule Forty-two,” he adds, reading from his
note-book. “ALL PERSONS MORE THAN A MILE HIGH TO LEAVE THE COURT.” Everybody looks at you.

## GM
**Reasoning beats rolling.** When a player sets out a fact in their own words and names who told
them or what shows it (the Pigeon, Seven, the tart-tin, the Hatter), use the matching "a player
explains…" outcome: it goes on the record with no roll. The Nonsense rolls below are for heroes who
only assert it. (The jury box seats twelve; six are on the board, Bill among them.)

**Rule Forty-two comes first, always:** before any evidence is heard, one hero either says who they are
(holding Who I Am) or argues the rule (Nonsense 12; losing raises the Queen’s **temper**). Either way it is settled
(`rule42`). Called as witnesses, the heroes all grow Tall together (tests −2) the moment Alice’s name
is read; settling Rule Forty-two, either way, brings everyone back to size before the evidence. Evidence held in the hand goes on the record with no roll (the Herald’s
notes: returned; the tart-tin: carried). Facts known only by hearsay are argued (Nonsense or Manners
12): on a failure the jury write down nothing, the Queen’s **temper** rises, and another hero may try. Allies in the gallery put a fact on
the record with no roll (the gardeners: carried; the Cat: motive; the Duchess: motive; the Gryphon and the Mock Turtle:
hand). Each fact on the record adds 1 to **Verdict**. A sentenced hero should plead now.
The court stays absurd whatever happens. Then the White Rabbit jumps up: “this paper has just been
picked up.”
