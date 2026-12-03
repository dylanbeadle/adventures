---
name: Croquet with the Queen
room: Croquet-Ground
enter:
  - if: "not visited the-croquet-ground"
    then:
      - reveal: Royal Pavilion
      - { move: The Queen of Hearts, to: J12 }
      - { move: The King of Hearts, to: L12 }
      - { move: The White Rabbit, to: N12 }
      - { move: The Knave of Hearts, to: B3 }
      - { give: flamingo, to: party }
on-event:
  round-start:
    - if: "temper >= 3 and temper < 5"
      then:
        - { adjust: temper, by: 1 }
  room-entered The Sea-Shore:
    - goto: the-sea-shore
  room-entered The Prison:
    - goto: the-duchess
choices:
  - play a stroke:
        then:
          - roll: croquet-stroke
  - talk to the grin in the air: the-cats-head
  - whisper with the White Rabbit: { goto: the-croquet-ground-whisper-with-the-white-rabbit }
  - tell the soldiers the driest thing you know: { if: "temper >= 1 and the-mouse.tracker.history >= 1", goto: the-croquet-ground-tell-the-soldiers-the-driest-thing-you-know }
  - the Dodo moves that the meeting adjourn for a Caucus-race: { if: "the-dodo.tracker.long_words >= 1", goto: the-croquet-ground-the-dodo-moves-that-the-meeting-adjourn-for-a }
  - slip away down to the sea: the-sea-shore
  - wander back along the rose walk: { if: "not visited the-procession", goto: the-rose-tree }
  - go to the trial: the-court-opens
tasks:
  - sneak off to the locked hut:
        test: { attribute: pluck, difficulty: 12 }
        pass:
          text: "While the Queen is shouting at someone else, you slip across to the hut and lift the bar."
          then:
            - { door: U9, to: open }
          goto: the-duchess
        fail:
          text: "A soldier who was an arch a moment ago stands up and sees you. You get there anyway, but the Queen saw."
          then:
            - { door: U9, to: open }
            - { adjust: temper, by: 1 }
          goto: the-duchess
  - break free of the soldiers:
        if: "temper >= 3"
        test: { attribute: pluck, difficulty: 12 }
        pass:
          text: "You slip between them like a card between two others, and they forget which of you they were holding."
          combat: end
        fail:
          text: "They hold on, and march you a step nearer the Queen."
          adjust: temper
          by: 1
  - "let the Queen win, nicely":
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "She’s so extremely... likely to win, that it’s hardly worth while finishing the game. The Queen smiles and passes on."
          adjust: temper
          by: -1
        fail: { text: You beat her hedgehog through an arch. Everyone sees., adjust: temper, by: 1 }
  - watch the Knave by the pavilion:
        if: "not holding verses"
        once: true
        test: { attribute: curiosity, difficulty: 12 }
        pass:
          text: "The Knave stands apart, turning a folded paper over and over. When the Queen shouts, he drops it in the grass, and you are there first."
          then:
            - { give: verses, to: party }
            - handout: the-verses
        fail: { text: The Knave bows and smiles. He looks like any other card. }
outcomes:
  - the soldiers close in:
        if: "temper >= 3"
        once: true
        then:
          - { place: [2 card-soldier], near: party }
          - combat: start
---
A curious croquet-ground: all ridges and furrows; the balls are live hedgehogs, the mallets live
flamingoes, and the soldiers double themselves up to make the arches. The players all play at once
without waiting for turns, quarrelling all the while, and in a very short time the Queen is in a
furious passion, shouting “Off with his head!” or “Off with her head!” about once in a minute.

## GM
Hand each hero a flamingo. Every stroke rolls `croquet-stroke`; a good one raises the Queen’s
**temper**. At 3, two soldiers stop being arches and close in (a fight starts): each round they hold
on, Temper +1. Break free (Pluck 12), knock them flat, tell them the driest thing you know (the Mouse),
or move that the meeting adjourn for a Caucus-race (the Dodo), and they are arches again. Playing a
stroke is also how you get about the ground: where the hedgehog goes, you follow. At 5, `off-with-their-heads`. A grin in the air is the
Cheshire Cat; the locked hut holds the Duchess; the Gryphon sleeps down by the sea.
