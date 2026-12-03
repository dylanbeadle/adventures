---
name: The procession
room: Rose Walk
enter:
  - if: "not visited the-procession"
    then:
      - cutscene: the-procession
      - reveal: Royal Pavilion
      - { move: The Queen of Hearts, to: K24 }
      - { move: The King of Hearts, to: L24 }
      - { move: The Knave of Hearts, to: M24 }
      - { move: The White Rabbit, to: N24 }
choices:
  - hide the gardeners in the flower-pot: { goto: the-procession-hide-the-gardeners-in-the-flower-pot }
  - let the soldiers take the gardeners: { goto: the-procession-let-the-soldiers-take-the-gardeners }
  - "say yes, you can play croquet": the-croquet-ground
tasks:
  - answer the Queen politely:
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "My name is Alice, so please your Majesty. And under your breath: Why, they’re only a pack of cards, after all."
        fail:
          text: "How should I know? It’s no business of MINE. The Queen turns crimson with fury. Off with her head! Off... Nonsense! says someone, and the Queen is silent, for now."
          adjust: temper
          by: 1
  - watch the Knave as he passes:
        test: { attribute: curiosity, difficulty: 12 }
        pass:
          text: "When the Queen shouts, the Knave starts, and a folded paper slips from his sleeve into the grass. Nobody else sees."
          then:
            - { give: verses, to: party }
            - handout: the-verses
        fail: { text: The Knave bows and smiles. He looks like any other card. }
---
First come ten soldiers carrying clubs; then ten courtiers; then the royal children, ornamented with
hearts; then the guests, mostly Kings and Queens, and among them the White Rabbit, smiling at
everything that’s said. Then the Knave of Hearts, carrying the King’s crown on a crimson velvet
cushion; and last of all, THE KING AND QUEEN OF HEARTS.

“Who is this?” says the Queen severely. “What’s your name, child?” And, seeing the roses: “Off with
their heads!”

## GM
Hiding the gardeners in the flower-pot saves them (an ally, `gardeners`): they’ll be at court. The
folded paper the Knave drops is the unsigned verses (if nobody sees it, the White Rabbit “picks it up”
for the trial). Then the Queen roars “Can you play croquet?” “Yes!”
