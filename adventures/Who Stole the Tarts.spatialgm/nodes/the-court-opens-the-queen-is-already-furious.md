---
name: The Queen is already furious
enter:
  - { place: [2 card-soldier], in: Court Floor }
  - if: "gryphon-ride"
    then:
      - { set: gryphon-ride, to: 0 }
      - { adjust: allies, by: -1 }
      - remove: gryphon
      - remove: mock-turtle
    else:
      - if: "duchess-friend"
        then:
          - { set: duchess-friend, to: 0 }
          - { adjust: allies, by: -1 }
          - remove: duchess
        else:
          - if: "gardeners"
            then:
              - { set: gardeners, to: 0 }
              - { adjust: allies, by: -1 }
              - remove: Two
              - remove: Five
              - remove: Seven
            else:
              - if: "cat-friend"
                then:
                  - { set: cat-friend, to: 0 }
                  - { adjust: allies, by: -1 }
                  - remove: cheshire-cat
                else:
                  - if: "hatter-ready"
                    then:
                      - { set: hatter-ready, to: 0 }
                      - { adjust: allies, by: -1 }
choices:
  - back: the-court-opens
---
The Queen has not forgotten the croquet. Two soldiers take their places beside you, and one of your friends in the gallery thinks better of standing with you, and slips out.
