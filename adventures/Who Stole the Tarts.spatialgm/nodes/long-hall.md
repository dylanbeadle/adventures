---
name: The long hall
room: The Long Hall
choices:
  - take the tiny golden key from the glass table:
        if: "not party.condition.small"
        then:
          - { give: golden-key, to: party }
          - remove: key-on-the-table
        else: too-big-too-small
  - drink from the DRINK ME bottle: { once: true, goto: long-hall-drink-from-the-drink-me-bottle }
  - eat the EAT ME cake: { once: true, goto: long-hall-eat-the-eat-me-cake }
  - look behind the curtain: little-door
  - listen to a pattering of feet: the-rabbit-returns
tasks:
  - try every door in the hall:
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: All locked. But on the second time round you come upon a low curtain you hadn’t noticed before.
          reveal: Curtain Nook
        fail:
          text: "All locked. You walk sadly down the middle, and find the curtain on the second time round, but it took a long time."
          then:
            - reveal: Curtain Nook
            - { adjust: late, by: 1 }
---
A long, low hall, lit up by a row of lamps hanging from the roof. There are doors all round it, and
they are all locked. In the middle stands a little three-legged table, all made of solid glass, with
nothing on it but a tiny golden key.

## GM
The key, the DRINK ME bottle and the EAT ME cake are on the board: the key and the bottle on the glass
table, the cake in the glass box underneath. The key fits only the little door behind the curtain; a
hero who is already Small can’t reach it (that is the book’s joke, and it ends in tears). Let the players work out the puzzle: Small to fit, but then too small to reach the key on
the table. The classic way to fail is the best scene: someone ends up Tall, can’t fit, and cries, and
the hall floods (`the-rabbit-returns`).
