---
name: Pig and pepper
room: Kitchen
enter:
  - if: "not visited the-kitchen"
    then:
      - { condition: Sneezing, to: party }
choices:
  - ask why the cat grins like that: { goto: the-kitchen-ask-why-the-cat-grins-like-that }
  - listen to the Duchess sing to the baby: { goto: the-kitchen-listen-to-the-duchess-sing-to-the-baby }
  - "take the baby, before they kill it":
        goto: the-kitchen-take-the-baby-before-they-kill-it
  - "out, into the fresh air":
        goto: the-crossroads
        then:
          - { condition: Sneezing, to: party, clear: true }
tasks:
  - dodge the saucepans:
        test: { attribute: pluck, difficulty: 12, modifier: -2 }
        pass:
          text: "The fire-irons, a shower of saucepans, plates and dishes: all miss. Oh, PLEASE mind what you’re doing!"
        fail: { text: An unusually large saucepan flies close by and very nearly carries off a nose., damage: 1, to: party }
  - slip past the cook into the larder:
        test: { attribute: pluck, difficulty: 12, modifier: -2 }
        pass:
          text: "Between a saucepan and a frying-pan, you’re through."
          then:
            - { door: X10, to: open }
          goto: the-larder
        fail:
          text: "The frying-pan catches you on the way, but you’re through."
          damage: 1
          to: party
          then:
            - { door: X10, to: open }
          goto: the-larder
  - watch the cook write her pepper list:
        once: true
        test: { attribute: curiosity, difficulty: 12, modifier: -2 }
        pass:
          text: "Between throws she scribbles on a scrap in a queer, cramped hand, rhyming under her breath, and tosses it on the dresser. Nobody stops you taking it."
          give: cooks-list
          to: party
        fail: { text: She sees you watching and throws the inkpot instead., damage: 1, to: party }
  - ask the cook about the Queen’s tarts:
        test: { attribute: manners, difficulty: 16, modifier: -2 }
        pass:
          text: "Shan’t. Then, stirring, ‘Pepper, mostly.’ HER Majesty knows what’s good. A frying-pan flies past your ear."
        fail:
          text: "Shan’t, says the cook, and throws the frying-pan."
          damage: 1
          to: party
---
A large kitchen, full of smoke from one end to the other. The Duchess sits on a three-legged stool in
the middle, nursing a baby; the cook leans over the fire, stirring a large cauldron of soup. There’s
certainly too much pepper in that soup, and too much of it in the air. Everyone sneezes except the
cook, and a large cat on the hearth, grinning from ear to ear.

## GM
Everyone is **Sneezing** here (tasks −2) until they leave. The Duchess is rude (“You don’t know much,
and that’s a fact”), sings “Speak roughly to your little boy”, and soon flings the baby at someone and
goes off to play croquet. The cook’s answer about tarts is a hint, not a fact. The larder holds two
clues.
