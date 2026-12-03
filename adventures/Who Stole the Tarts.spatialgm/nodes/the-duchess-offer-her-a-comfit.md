---
name: Offer her a comfit
enter:
  - { adjust: comfits, by: -1, target: Alice }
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
choices:
  - back: the-duchess
---
She takes it, and squeezes your arm, and tells you everything about the box on the ears.
