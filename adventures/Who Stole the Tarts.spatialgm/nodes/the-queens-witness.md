---
name: The Queen’s witness
choices:
  - "the Mouse objects, at length, with history":
        if: "the-mouse.tracker.history >= 1"
        once: true
        then:
          - { adjust: history, by: -1, target: The Mouse }
          - { adjust: temper, by: -1 }
        goto: alice-is-called
  - "say who you are, and that’s that":
        if: "holding who-i-am"
        once: true
        then:
          - { adjust: temper, by: -1 }
        goto: alice-is-called
tasks:
  - rebut the Executioner:
        once: true
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "Stuff and nonsense! The Executioner, who only knows about cutting off heads, can’t find one to cut, and sits down. The Queen bites her lip."
          adjust: temper
          by: -1
          goto: alice-is-called
        fail:
          text: "The jury, who believe whoever spoke last, rub out what they wrote about the Knave, and write HEADS instead. It will have to be proved again."
          then:
            - { adjust: temper, by: 1 }
            - if: "has record carried"
              then:
                - remove: { list: record, entry: carried }
                - { adjust: verdict, by: -1 }
          goto: alice-is-called
---
“Call the next witness!” says the Queen, before the King can. The Executioner shuffles into the box,
and says that the hero who has been doing all the talking has a very suspicious head, and that the
Knave was home in bed, and that he knows because he looked. The jury write it all down, very fast.

## GM
The Queen’s counter-move, once, when the record starts to go against her (Verdict 2+). A hero holding
Who I Am answers it with no roll. On a failed rebuttal **carried** comes off the record (Verdict −1,
Temper +1): it goes back on the same way it went on the first time.
