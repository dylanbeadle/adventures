---
name: The moral of that
room: The Prison
enter:
  - if: "not visited the-duchess"
    then:
      - { door: U9, to: open }
choices:
  - offer her a comfit: { if: "alice.tracker.comfits >= 1 and not duchess-friend", goto: the-duchess-offer-her-a-comfit }
  - back to the croquet: the-croquet-ground
tasks:
  - ask why she boxed the Queen’s ears:
        once: true
        test: { attribute: manners, difficulty: 16 }
        pass:
          text: "She came to my kitchen, my dear, and said my Cook’s tarts were better than her own, then had her Knave carry hers off to be peppered! And then said she never said so. So I boxed her ears. And the moral of that is, Be what you would seem to be."
          then:
            - if: "not duchess-friend"
              then:
                - { set: duchess-friend, to: 1 }
                - { adjust: allies, by: 1 }
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add:
                      list: clues
                      entry: The Duchess says the Queen called the Cook’s peppered tarts better than her own
        fail:
          text: "Tut, tut, child! Everything’s got a moral, if only you can find it, she says, digging her sharp little chin into your shoulder; and the moral of that is, Be what you would seem to be. Some Queens aren’t. Ask the King."
          then:
            - add:
                  list: threads
                  entry: The Duchess hints the Queen isn’t what she seems; ask the King
  - remind her you kept the baby safe:
        if: "baby-saved"
        once: true
        test: { attribute: manners, difficulty: 8 }
        pass:
          text: "You dear old thing! You took that baby off my hands, and the moral of that is, one good turn deserves another. And she tells you everything about the box on the ears."
          then:
            - if: "not duchess-friend"
              then:
                - { set: duchess-friend, to: 1 }
                - { adjust: allies, by: 1 }
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add:
                      list: clues
                      entry: The Duchess says the Queen called the Cook’s peppered tarts better than her own
        fail:
          text: "She tells you everything, and three morals besides, and four more after that."
          then:
            - if: "not duchess-friend"
              then:
                - { set: duchess-friend, to: 1 }
                - { adjust: allies, by: 1 }
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add:
                      list: clues
                      entry: The Duchess says the Queen called the Cook’s peppered tarts better than her own
            - { adjust: late, by: 1 }
  - show her the Cook’s list and the verses:
        if: "holding cooks-list and holding verses"
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: "That’s Cook’s hand, says the Duchess. She writes everything in rhyme, the shopping, the pepper, the lot. And the moral of that is, never let your cook write poetry."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: The Duchess knows the verses are in the Cook’s hand
        fail:
          text: "Cook’s, of course, says the Duchess, once she has found her spectacles and the moral of spectacles. Look at the pepper on it."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: The Duchess knows the verses are in the Cook’s hand
            - { adjust: late, by: 1 }
---
“You can’t think how glad I am to see you again, you dear old thing!” The Duchess, out of the pepper,
is in a very pleasant temper. She tucks her arm into yours. Perhaps it was only the pepper that made
her so savage. “Everything’s got a moral, if only you can find it.”

## GM
The Duchess gives **motive** (why she boxed the Queen’s ears) and, shown the Cook’s list beside the
verses, **hand**. If the heroes kept the baby safe, she trusts them at once. When the Queen appears
(“either you or your head must be off!”) she takes her choice and is gone in a moment.
