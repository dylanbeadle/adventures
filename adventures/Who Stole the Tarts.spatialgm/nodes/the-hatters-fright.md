---
name: The Hatter’s fright
choices:
  - put the Dormouse in the teapot: { goto: the-hatters-fright-put-the-dormouse-in-the-teapot }
  - back to the tea-table: the-tea-party
tasks:
  - help the Hatter rehearse his evidence:
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "I’m a poor man, your Majesty, he rehearses, and I hadn’t but just begun my tea, not above a week or so, and the Knave went twinkling by with a dish, out and back, and the tarts, the concert, she whispered to the Duchess the peppered ones were the best she ever had, the twinkling of the tea, and then she said she never said so. Again, more slowly. He’ll say it in court."
          then:
            - if: "not hatter-ready"
              then:
                - { set: hatter-ready, to: 1 }
                - { adjust: allies, by: 1 }
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add: { list: clues, entry: The Hatter overheard the Queen whisper to the Duchess that the peppered tarts were the best she ever had }
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add: { list: clues, entry: The Hatter saw the Knave carry the dish out and back }
        fail:
          text: "I’m a poor man, the Hatter begins, and bites a piece out of his teacup. Try again, but Time is passing."
          adjust: late
          by: 1
          then:
            - add: { list: threads, entry: The Hatter could still be helped to rehearse }
  - listen to the Dormouse talking in its sleep:
        once: true
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: "A dish went by, it murmurs, with a cloth on, and came back again, pepper, I sneezed into the treacle. Then Twinkle, twinkle, twinkle, twinkle, until they pinch it."
          then:
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add: { list: clues, entry: The Dormouse says the dish went by under a cloth and came back peppery }
        fail:
          text: "Once upon a time there were three little sisters, and they lived at the bottom of a well, a treacle-well. It is still telling it when you stop listening."
          adjust: late
          by: 1
---
At the word “tarts” the Hatter turns pale and shakes his watch. He is to be the first witness, and the
Queen has had it in for him since the concert, when she bawled out “He’s murdering the time! Off with
his head!” “And ever since that,” he says mournfully, “he won’t do a thing I ask! It’s always six
o’clock now.” He hums, miserably: “Twinkle, twinkle, little
bat! How I wonder what you’re at!”

## GM
Two facts may come out here. Helping the Hatter makes him an ally who testifies well (`hatter-ready`)
and gives **motive** now; at court he puts *returned* on the record, and *motive* too only if Time is
his friend again (`time-friend`). The Dormouse, asleep, gives **returned**.
