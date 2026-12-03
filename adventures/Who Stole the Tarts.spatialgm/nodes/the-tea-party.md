---
name: A mad tea-party
encounter: the-mad-tea-party
room: Tea Table
enter:
  - if: "not visited the-tea-party"
    then:
      - if: "not visited the-tea-party"
        then:
          - { adjust: late, by: 1 }
choices:
  - "sit down anyway, there’s PLENTY of room":
        then:
          - roll: move-one-place
          - { move: The Hatter, to: K14 }
          - { move: The March Hare, to: L14 }
  - ask about the Queen’s tarts: the-hatters-fright
  - peek into the house with ears: { goto: the-tea-party-peek-into-the-house-with-ears }
  - go in at the door in the tree: { goto: the-tea-party-go-in-at-the-door-in-the-tree }
  - back the way you came: the-crossroads
tasks:
  - why is a raven like a writing-desk:
        once: true
        test: { attribute: nonsense, difficulty: 16 }
        pass:
          text: "You haven’t the slightest idea, and say so. Nor I, says the Hatter, delighted that you haven’t either. Time, who was listening, likes a guest who doesn’t waste him on riddles that have no answers, and lets you have a minute back."
          adjust: late
          by: -1
        fail:
          text: "Have you guessed the riddle yet? No, I give it up. Nor I. Time goes by, and nobody minds but the White Rabbit."
          adjust: late
          by: 1
  - make peace with Time:
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "If you only kept on good terms with him, he’d do almost anything you liked with the clock. You whisper a hint to Time, politely, and round goes the clock in a twinkling."
          then:
            - { set: time-friend, to: 1 }
            - { adjust: late, by: -2 }
        fail:
          text: "You beat him, says the Hatter darkly. He won’t stand beating. It is still six o’clock."
---
A table set out under a tree in front of the house, and the March Hare and the Hatter having tea at
it, a Dormouse fast asleep between them. They’re all crowded together at one corner. “No room! No
room!” they cry out. “Have some wine,” says the March Hare. There isn’t any.

“Your hair wants cutting,” says the Hatter.

## GM
It is always six o’clock here, ever since the Hatter quarrelled with Time at the Queen’s concert.
Making peace with Time is the best way to turn the Late clock back (−2, once). The door in the tree
is one way: the garden never leads back to the wood, so a kitchen not yet visited is lost. Every time the Hatter
wants a clean cup, everyone moves one place on (roll `move-one-place`).
