---
name: The tidy little room
room: Tidy Room
choices:
  - take the gloves and the fan:
        then:
          - { give: white-gloves, to: party }
          - { give: fan, to: party }
  - drink from the unlabelled bottle:
        goto: stuck-in-the-house
        then:
          - { condition: Small, to: party, clear: true }
          - { condition: Tall, to: party }
  - out of the door and into the wood: the-wood
tasks:
  - search the Herald’s desk:
        test: { attribute: curiosity, difficulty: 12 }
        pass:
          text: "Under the gloves, the Herald’s notes. Read them."
          then:
            - handout: heralds-notes
            - { give: heralds-notes, to: party }
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add:
                      list: clues
                      entry: The tarts were back on the Queen’s pantry shelf the next morning (the Herald’s notes)
        fail:
          text: You find the notes just as the Rabbit’s voice comes up the stairs. Mary Ann! Mary Ann!
          then:
            - handout: heralds-notes
            - { give: heralds-notes, to: party }
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add:
                      list: clues
                      entry: The tarts were back on the Queen’s pantry shelf the next morning (the Herald’s notes)
            - { adjust: late, by: 1 }
---
A tidy little room with a table in the window: a fan and two or three pairs of tiny white kid gloves,
and near the looking-glass a little bottle. No label this time. “I know SOMETHING interesting is sure
to happen,” says somebody, “whenever I eat or drink anything.”

## GM
The Herald’s notes give the fact **returned**. Whoever drinks the bottle grows Tall at once and too
fast: go to `stuck-in-the-house`.
