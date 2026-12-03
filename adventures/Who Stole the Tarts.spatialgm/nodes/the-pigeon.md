---
name: Serpent!
room: The Highest Tree
enter:
  - if: "not visited the-pigeon"
    then:
      - if: "not visited the-pigeon"
        then:
          - { adjust: late, by: 1 }
choices:
  - creep up the tree while you’re Small: { if: "party.condition.small", goto: the-pigeon-creep-up-the-tree-while-you-re-small }
  - stretch your long neck up to the nest: { if: "party.condition.tall", goto: the-pigeon-stretch-your-long-neck-up-to-the-nest }
  - Bill climbs up with his ladder: { if: "bill-the-lizard.tracker.ladder >= 1", goto: the-pigeon-bill-climbs-up-with-his-ladder }
  - "climb down again, back into the wood": the-wood
tasks:
  - convince her you’re not a serpent:
        if: "not party.condition.small"
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "A likely story! she shrieks. Serpents always say that. I see everything from up here, and I saw the Knave of Hearts creep along that path on a summer day with a covered dish, to the little house in the clearing, and back again an hour later, which is just what a serpent would do! Be off!"
          then:
            - if: "not carried"
              then:
                - { set: carried, to: 1 }
                - add:
                      list: clues
                      entry: The Pigeon saw the Knave carry a covered dish to the Duchess’s house and back
        fail:
          text: "Serpent, I say again! She beats you about the face with her wings until you climb down, shrieking that the Frog-Footman lets every serpent in."
          damage: 1
          to: party
          then:
            - add: { list: threads, entry: The Pigeon says the Frog-Footman lets everyone in }
---
The highest tree in the wood. A large pigeon flies into the face of whoever comes up (a Tall hero’s
neck looks very like a serpent from up here), beating at them with its wings. “Serpent! I’ve tried
the roots of trees, and I’ve tried banks, and I’ve tried hedges, but those serpents! There’s no
pleasing them!”

## GM
A Small hero creeps up unnoticed; a Tall one reaches the nest and is shrieked at, but hears it all
(and is pecked); Bill’s Ladder works; anyone can try to talk her round (Manners 12). Every way gives the
fact **carried**, always as an accusation.
