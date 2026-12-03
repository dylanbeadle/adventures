---
name: The verses
enter:
  - if: "not visited the-verses"
    then:
      - handout: the-verses
choices:
  - say you don’t believe there’s an atom of meaning in it: { goto: the-verses-say-you-don-t-believe-there-s-an-atom-of-meaning-in-i }
  - let the jury consider their verdict: sentence-first
  - let the Duchess or the Mock Turtle say whose hand it is: { if: "hand and not has record hand and (duchess-friend or gryphon-ride)", goto: the-verses-let-the-duchess-or-the-mock-turtle-say-whose-hand-it }
tasks:
  - hold the Cook’s list up beside the verses:
        if: "holding cooks-list and not has record hand"
        once: true
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: "The same queer, cramped hand, the same pepper on the ink. The jury write down PEPPER."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: "The verses and the Cook’s list are in the same hand, shown in court"
            - if: "hand and not has record hand"
              then:
                - add: { list: record, entry: hand }
                - { adjust: verdict, by: 1 }
        fail:
          text: "The jury can’t see from there. They write down LOOPS, and you will have to say it plainly."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: "The verses and the Cook’s list are in the same hand, shown in court"
  - say plainly whose hand it is:
        if: "hand and not has record hand"
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "It’s the Cook’s hand, and you can say how you know. The jury write down COOK."
          then:
            - if: "hand and not has record hand"
              then:
                - add: { list: record, entry: hand }
                - { adjust: verdict, by: 1 }
        fail:
          text: "The jury write down HAND, and look at their own. The Queen glares."
          adjust: temper
          by: 1
  - read the last verse aright:
        if: "not has record motive"
        once: true
        test: { attribute: nonsense, difficulty: 16 }
        pass:
          text: "HIM is the King. SHE is the Queen. THEM is the tarts, the peppered ones. She liked them best, better than her own! The Queen goes purple."
          then:
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add:
                      list: clues
                      entry: "Read aloud in court: she liked them best"
            - if: "motive and not has record motive"
              then:
                - add: { list: record, entry: motive }
                - { adjust: verdict, by: 1 }
        fail:
          text: "Why, there they are! says the King, pointing to the tarts on the table. Nothing can be clearer than THAT. It isn’t clearer at all."
---
“Are they in the prisoner’s handwriting?” asks a juryman. “No, they’re not,” says the White Rabbit,
“and that’s the queerest thing about it.” “Begin at the beginning,” the King says gravely, “and go on
till you come to the end: then stop.” The White Rabbit reads. “—said I could not swim—” muses the King.
“You can’t swim, can you?” he adds, turning to the Knave. The Knave shakes his head sadly. “Do I look
like it?” (He is made entirely of cardboard.)

## GM
Read the verses (handout). Two facts can be made here: **hand** (with the Cook’s list, or by reminding
the court who recognised it) and **motive** (reading the last verse aright). Choosing “not an atom of
meaning” is Alice’s own line, and a fine one: it simply ends the evidence.
