---
name: The Caucus-race
room: The Bank
choices:
  - run a Caucus-race: { once: true, goto: caucus-race-run-a-caucus-race }
  - tell them the driest thing you know: { if: "the-mouse.tracker.history >= 1", once: true, goto: caucus-race-tell-them-the-driest-thing-you-know }
  - listen to the Mouse’s history: { goto: caucus-race-listen-to-the-mouse-s-history }
  - go after the White Rabbit: the-rabbits-errand
tasks:
  - ask the Lory and the Duck what they saw from the water:
        once: true
        test: { attribute: curiosity, difficulty: 12 }
        pass:
          text: "The Lory, who is older and must know better, once looked through the keyhole of the little door on a summer day and saw somebody flat carry a covered dish out of the garden towards the wood. Ask the Pigeon, says the Duck; she sees everything from her tree."
          add: { list: threads, entry: Ask the Pigeon in the wood what she saw }
        fail:
          text: "I am older than you, and must know better, says the Lory, and will say nothing else."
  - find a prize for everybody:
        once: true
        test: { attribute: curiosity, difficulty: 8 }
        pass:
          text: "A box of comfits, luckily dry, exactly one a-piece all round; and for the giver, her own thimble, presented back to her with a short speech. They all cheer, and everyone feels a great deal better."
          heal: 2
          to: party
        fail:
          text: "Nothing in anybody’s pockets but a thimble. The Dodo presents it to its owner, with a speech; everyone cheers, and you look as solemn as you can."
---
A queer-looking party on the bank, all dripping wet, cross, and uncomfortable. “Sit down, all of you,
and listen to me! I’LL soon make you dry enough!” says somebody important.

## GM
The Mouse’s player may spend a Dry history first (the book’s order: the history, then the race); the
Dodo’s player starts the race if they like. Prizes for the race come out of Alice’s pockets but don’t
spend her Comfits. Prizes: Alice’s comfits, one
a-piece; her own thimble, presented back to her. Then a little pattering of footsteps: the White
Rabbit, hunting for his gloves and fan.
