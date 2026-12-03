---
name: The Frog-Footman
encounter: the-duchess-house
room: The Clearing
enter:
  - if: "not visited the-footman"
    then:
      - { adjust: late, by: 1 }
choices:
  - open the door and go in:
        goto: the-kitchen
        then:
          - { door: O19, to: open }
  - back to the crossroads: the-crossroads
tasks:
  - argue with the Footman:
        once: true
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "There might be some sense in knocking if we had the door between us, he says. Now the Knave HAD the door between us, on a summer day, with a dish under a cloth. So I let him in. And out."
          then:
            - if: "not carried"
              then:
                - { set: carried, to: 1 }
                - add: { list: clues, entry: The Frog-Footman let the Knave in with a covered dish }
              else:
                - { adjust: late, by: -1 }
        fail:
          text: "I shall sit here, the Footman remarks, on and off, for days and days. A large plate comes skimming out of the house and just grazes his nose; it is stamped with a crest of hearts, which is odd in a Duchess’s house."
          damage: 1
          to: party
          then:
            - add:
                  list: threads
                  entry: A plate with the hearts crest came out of the Duchess’s kitchen
  - "ask him politely, as one footman might ask another":
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "He considers the sky, and answers a question you didn’t ask. Tomorrow, he says, or next day, maybe; the Knave came on a summer day, which was neither; he was inside with a dish under a cloth, and knocked, so I let him out. There might be some sense in that."
          then:
            - if: "not carried"
              then:
                - { set: carried, to: 1 }
                - add: { list: clues, entry: The Frog-Footman let the Knave in with a covered dish }
        fail:
          text: "Anything you like, says the Footman, and begins whistling; a dish flies out of the door behind him, stamped with hearts."
          then:
            - add:
                  list: threads
                  entry: A dish with the hearts crest flew out of the Duchess’s kitchen
---
A footman in livery, with a round face and large eyes like a frog, sits on the ground near the door,
staring stupidly up into the sky. From inside: a constant howling and sneezing, and every now and
then a great crash.

“There’s no sort of use in knocking,” says the Footman, “and that for two reasons. First, because I’m
on the same side of the door as you are.”

## GM
He never answers the question asked; he answers the next one. Out-argued, he gives the fact
**carried**. The door isn’t locked.
