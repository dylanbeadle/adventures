---
name: The Mock Turtle’s story
room: The Sea-Shore
enter:
  - if: "not visited the-sea-shore"
    then:
      - if: "not visited the-sea-shore"
        then:
          - { adjust: late, by: 1 }
choices:
  - ask the Gryphon what the fun is: { goto: the-sea-shore-ask-the-gryphon-what-the-fun-is }
  - ask the Gryphon to see about a sentence: { if: "party.condition.sentenced", goto: the-sea-shore-ask-the-gryphon-to-see-about-a-sentence }
  - ask the Mock Turtle to sing: { goto: the-sea-shore-ask-the-mock-turtle-to-sing }
  - fly to the trial on the Gryphon’s back:
        if: "gryphon-ride"
        goto: the-court-opens
        then:
          - cutscene: the-gryphon-flies
  - back up to the croquet: the-croquet-ground
tasks:
  - dance the Lobster Quadrille:
        if: "not gryphon-ride"
        test: { attribute: pluck, difficulty: 12 }
        pass:
          text: "Advance twice, set to partners, change lobsters, throw them as far out to sea as you can! Will you, won’t you, will you, won’t you, will you join the dance? The Gryphon is delighted: he’ll fly you to the trial, and stand up for you there."
          then:
            - if: "not gryphon-ride"
              then:
                - { set: gryphon-ride, to: 1 }
                - { adjust: allies, by: 1 }
                - { adjust: late, by: -1 }
        fail:
          text: You tread on the Mock Turtle’s flappers. He sobs. Hjckrrh! says the Gryphon. Try the second figure?
          adjust: late
          by: 1
  - show the Mock Turtle the Cook’s list and the verses:
        if: "holding cooks-list and holding verses"
        test: { attribute: nonsense, difficulty: 8 }
        pass:
          text: "Mystery, ancient and modern, with Seaography, he says, sobbing; and Writhing. The same hand. Look at the loops. Look at the pepper."
          then:
            - if: "not hand"
              then:
                - { set: hand, to: 1 }
                - add:
                      list: clues
                      entry: The Mock Turtle says the verses and the Cook’s list are in the same hand
        fail:
          text: "I could tell you, he sobs, but it would take ten hours the first day, nine the next. Ask again, more slowly."
          adjust: late
          by: 1
---
A Gryphon lies fast asleep in the sun. Further on, on a little ledge of rock, the Mock Turtle sits sad
and lonely, sighing as if his heart would break. “Once,” he says at last, with a deep sigh, “I was a
real Turtle.”

## GM
Down here nobody is executed: a **Sentenced** hero may ask the Gryphon to see about it (it costs Late).
Dancing makes the Gryphon a friend (`gryphon-ride`, Late −1, once): he flies them to court. The Mock Turtle
reads handwriting: **hand**. Far off, a cry: “The trial’s beginning!”
