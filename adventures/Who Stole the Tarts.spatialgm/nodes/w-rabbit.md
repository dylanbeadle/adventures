---
name: W. RABBIT
encounter: the-rabbits-house
room: Front Garden
choices:
  - go in without knocking:
        goto: tidy-room
        then:
          - { door: O16, to: open }
  - go round to the wood: the-wood
tasks:
  - ask Pat what he’s seen:
        test: { attribute: manners, difficulty: 8 }
        pass:
          text: "Sure, yer honour, the Knave come by this way on a summer day wid a dish under a cloth, going toward the Duchess’s, I never saw what come after. Ask the Pigeon; she sees everything, at all, at all."
        fail:
          text: "Digging for apples, yer honour! And I don’t like it, yer honour, at all, at all. Pat won’t say more."
---
A neat little house, with a bright brass plate on the door: W. RABBIT. In the garden, between the
cucumber-frames, someone is digging. “Digging for apples, yer honour!”

## GM
Pat’s answer is a pointer, not a fact: it sends the heroes to the Pigeon’s tree and the Duchess’s
house. Inside: the Rabbit’s gloves, his fan, an unlabelled bottle, and his notes.
