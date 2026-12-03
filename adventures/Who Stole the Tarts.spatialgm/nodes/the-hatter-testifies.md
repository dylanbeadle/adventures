---
name: The first witness
room: Witness Box
choices:
  - ask the March Hare whether it is true: { goto: the-hatter-testifies-ask-the-march-hare-whether-it-is-true }
  - call the next witness:
        goto: the-cook-testifies
        then:
          - remove: hatter
outcomes:
  - the Hatter tells what he saw:
        if: "hatter-ready"
        once: true
        then:
          - if: "not returned"
            then:
              - { set: returned, to: 1 }
              - add: { list: clues, entry: The Hatter testified that the Knave carried the dish out and back }
          - if: "returned and not has record returned"
            then:
              - add: { list: record, entry: returned }
              - { adjust: verdict, by: 1 }
  - Time is on the Hatter’s side: { if: "hatter-ready and time-friend and motive and not has record motive", once: true, goto: the-hatter-testifies-time-is-on-the-hatter-s-side }
tasks:
  - prompt the Hatter from the gallery:
        if: "not hatter-ready"
        once: true
        test: { attribute: manners, difficulty: 16 }
        pass:
          text: "And the Knave went by our table, the Hatter blurts, out with a dish and back with it! The jury write down DISH."
          then:
            - if: "not returned"
              then:
                - { set: returned, to: 1 }
                - add: { list: clues, entry: The Hatter testified that the Knave carried the dish out and back }
            - if: "returned and not has record returned"
              then:
                - add: { list: record, entry: returned }
                - { adjust: verdict, by: 1 }
        fail:
          text: "I’m a poor man, your Majesty, the Hatter begins. You’re a very poor speaker, says the King, and the Hatter hurries out without his shoes."
---
The first witness is the Hatter, with a teacup in one hand and a piece of bread-and-butter in the
other. “I beg pardon, your Majesty, for bringing these in.” The Queen puts on her spectacles and
stares at him. “Give your evidence,” says the King, “and don’t be nervous, or I’ll have you executed
on the spot.” The Hatter bites a large piece out of his teacup.

## GM
If the heroes helped him at the tea-party, the Hatter gets through it (the outcome: Verdict +1).
Otherwise he’s hopeless unless someone prompts him. Then the Queen asks for “the list of the singers
in the last concert”, and he flees.
