---
name: The larder
room: Larder
choices:
  - take the tart-tin:
        once: true
        then:
          - { give: tart-tin, to: party }
          - remove: tart-tin-on-the-shelf
          - { set: tin-taken, to: 1 }
          - if: "not carried"
            then:
              - { set: carried, to: 1 }
              - add:
                    list: clues
                    entry: "A tart-tin with the Queen’s hearts crest in the Duchess’s larder, crusted with pepper"
  - take the Cook’s list:
        once: true
        then:
          - { give: cooks-list, to: party }
          - remove: cooks-list-on-the-nail
          - { set: list-taken, to: 1 }
  - back through the kitchen: the-kitchen
---
Shelves of pepper, and more pepper, and a sack of pepper. Among the cook’s black pans, one tart-tin
that doesn’t look like the others: it is stamped with a crest of hearts. On a nail, a list in a queer,
cramped hand, and every line of it rhymes.

## GM
The tart-tin gives the fact **carried**. The Cook’s list is the key to the fact **hand**: whoever
compares it with the unsigned verses (the Duchess, the Mock Turtle, or the heroes at court) sees the
same queer hand. It is a pepper-and-shopping list in rhyme, nothing more: it gives no other fact. Let
the players read it (the item’s text); don’t tell them what it means.
