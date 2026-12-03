---
name: Advice from a Caterpillar
room: Mushroom Glade
choices:
  - "say you can’t explain yourself, because you’re not yourself":
        goto: the-caterpillar-say-you-can-t-explain-yourself-because-you-re-no
  - take a piece from each side of the mushroom:
        then:
          - { give: mushroom, to: party }
  - back into the wood: the-wood
tasks:
  - answer “Who are YOU?” truly:
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "The Caterpillar looks at you for a long time. Keep your temper, it says; and then, crawling away, One side will make you grow taller, and the other side will make you grow shorter."
          give: who-i-am
          to: party
        fail:
          text: Explain yourself! You can’t. You! says the Caterpillar contemptuously. Who are YOU? But it lets you have the mushroom all the same.
          give: mushroom
          to: party
  - "recite \"You are old, Father William\"":
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "That is not said right, says the Caterpillar. It is wrong from beginning to end, it says decidedly, and there is silence for some minutes. Then it lets you have the mushroom anyway."
          give: mushroom
          to: party
        fail: { text: It comes out different. The Caterpillar puffs away without speaking for some minutes. }
---
A large blue caterpillar sits on top of the mushroom with its arms folded, quietly smoking a long
hookah. The Caterpillar and you look at each other for some time in silence. At last it takes the
hookah out of its mouth and addresses you in a languid, sleepy voice.

“Who are YOU?”

## GM
One hero answers for all. A true answer, said and meant, earns every hero a **Who I Am** (the
item goes to the party): once, it stops that
hero becoming Muddled; at court it defeats Rule Forty-two. The mushroom lets a hero change size at
will (the rule set’s *Size*). The Caterpillar’s advice, “Keep your temper”, is worth remembering at
croquet.
