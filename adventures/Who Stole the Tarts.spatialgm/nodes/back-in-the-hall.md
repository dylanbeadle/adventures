---
name: Through the door in the tree
encounter: the-long-hall-again
room: Curtain Nook
choices:
  - "you know the way now, key first and then the last drops":
        if: "garden-seen"
        then:
          - { condition: Tall, to: party, clear: true }
          - { condition: Small, to: party }
          - { door: AD18, to: open }
        goto: the-garden-gate
  - nibble the mushroom till you’re about a foot high:
        if: "holding mushroom"
        then:
          - { condition: Tall, to: party, clear: true }
          - { condition: Small, to: party }
          - { give: golden-key, to: party }
          - { door: AD18, to: open }
        goto: the-garden-gate
  - "hold the Rabbit’s fan, and drop it in time":
        if: "holding fan"
        then:
          - { condition: Tall, to: party, clear: true }
          - { condition: Small, to: party }
          - { give: golden-key, to: party }
          - { door: AD18, to: open }
        goto: the-garden-gate
tasks:
  - find the last of the DRINK ME:
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: There are just enough drops at the bottom of the bottle for everyone. This time you remember to take the key first.
          then:
            - { give: golden-key, to: party }
            - { condition: Tall, to: party, clear: true }
            - { condition: Small, to: party }
            - { door: AD18, to: open }
          goto: the-garden-gate
        fail:
          text: "You find the bottle and the key, and get it right in the end. It takes a long time."
          then:
            - { give: golden-key, to: party }
            - { condition: Tall, to: party, clear: true }
            - { condition: Small, to: party }
            - { door: AD18, to: open }
            - { adjust: late, by: 1 }
          goto: the-garden-gate
---
In you go, and once more you are in the long hall, close to the little glass table. “Now, I’ll manage
better this time.” The tiny golden key is still lying on the table.

## GM
The right size now, the heroes can simply take the key. Then they need to be Small: the mushroom, the
fan, or the last of the DRINK ME. The garden is through the little door.
