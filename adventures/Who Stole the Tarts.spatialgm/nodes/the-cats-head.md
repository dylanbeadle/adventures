---
name: A cat may look at a king
enter:
  - if: "not alive the-cheshire-cat"
    then:
      - { place: [cheshire-cat], near: party }
choices:
  - "say it belongs to the Duchess, so they’d better ask HER":
        goto: the-cats-head-say-it-belongs-to-the-duchess-so-they-d-better-ask
  - back to the game: the-croquet-ground
tasks:
  - settle the argument about the Cat’s head:
        test: { attribute: nonsense, difficulty: 12 }
        pass:
          text: "You can’t cut off a head unless there’s a body to cut it off from, you say; and then the King’s side, and then the Queen’s, until nobody knows. The Cat’s head fades away, grinning. The King, quite relieved, whispers that his dear sent her own tarts back to the kitchen and ate the Cook’s, every one, and he can’t think why. Better than her own! Don’t tell her I said so."
          then:
            - if: "not cat-friend"
              then:
                - { set: cat-friend, to: 1 }
                - { adjust: allies, by: 1 }
            - if: "not motive"
              then:
                - { set: motive, to: 1 }
                - add:
                      list: clues
                      entry: The King saw the Queen send her own tarts back and eat the Cook’s
        fail:
          text: "The executioner, the King and the Queen all talk at once. The Queen says everybody will be executed, all round."
          adjust: temper
          by: 1
---
A grin appears in the air; then eyes; then a whole head. “How are you getting on?” says the Cheshire
Cat. The King doesn’t like the look of it at all, “however, it may kiss my hand if it likes.” “I’d
rather not,” the Cat remarks. “A cat may look at a king,” says someone. “Well, it must be removed,”
says the King. “Off with his head!” says the Queen, without even looking round.

## GM
The executioner’s argument is that you can’t cut off a head without a body; the King’s, that anything
with a head can be beheaded; the Queen’s, that if something isn’t done she’ll execute everybody.
Settling it saves the Cat (an ally) and loosens the King’s tongue: the fact **motive**.
