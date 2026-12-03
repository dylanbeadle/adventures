---
name: The second witness
room: Witness Box
enter:
  - { place: [cook], in: Witness Box }
choices:
  - call the next witness:
        goto: alice-is-called
        then:
          - remove: cook
tasks:
  - "ask her to write down Pepper, mostly, for the jury":
        if: "not holding cooks-list"
        once: true
        test: { attribute: nonsense, difficulty: 16 }
        pass:
          text: "The King thinks it a capital idea. The cook writes PEPPER MOSTLY, in a queer, cramped hand, and every juror can see it is the hand of the verses the Rabbit is holding. She notices, too, and is gone."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: "The Cook wrote for the jury, in the hand of the verses"
            - if: "hand and not has record hand"
              then:
                - add: { list: record, entry: hand }
                - { adjust: verdict, by: 1 }
            - remove: cook
        fail:
          text: "Shan’t, says the cook, and that is that."
          remove: cook
  - cross-examine the cook with her own list:
        if: "holding cooks-list"
        once: true
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "What are tarts made of? Pepper, mostly. And who wrote THIS? The cook looks at her own list, and at the verses the Rabbit is holding up, and turns the colour of a beetroot. Treacle, says a sleepy voice behind her, and in the confusion the cook disappears. But the jury saw her face."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: "The Cook went red at her own list, so she wrote the verses"
            - if: "hand and not has record hand"
              then:
                - add: { list: record, entry: hand }
                - { adjust: verdict, by: 1 }
            - remove: cook
        fail:
          text: "Shan’t, says the cook. Collar that Dormouse! shrieks the Queen. By the time the court settles, the cook has disappeared."
          remove: cook
---
The next witness is the Duchess’s cook. She carries the pepper-box in her hand; the people near the
door begin sneezing all at once. “Give your evidence,” says the King.

“Shan’t,” says the cook.

“Your Majesty must cross-examine THIS witness,” says the White Rabbit, low.

## GM
“What are tarts made of?” “Pepper, mostly.” “Treacle,” says the Dormouse, and is turned out. A hero
holding the Cook’s list can corner her before she vanishes; without it, a hero may get her to write
something for the jury (Nonsense 16). Either puts *hand* on the record. Then the White Rabbit fumbles
over the list and reads out, at the top of his shrill little voice: “Alice!”
