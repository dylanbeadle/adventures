---
name: Curiouser Oracle
license: CC-BY-4.0
author: Book to Campaign (Spatial GM)
tables:
  answer:
    name: Answer
    roll: d6
    rows:
      1-: No — and it gets curiouser.
      2: No.
      3: "No, but it might have been yesterday."
      4: "Yes, but not in the way you mean."
      5: Yes.
      6+: Yes — and something more besides.
  whim:
    name: Wonderland whim
    roll: d8
    rows:
      1: { text: "The White Rabbit hurries past, looking at his watch", then: { adjust: late, by: 1 } }
      2: "A grin appears in the air; the rest of the Cat follows, or doesn't."
      3: "Everyone sneezes. Somewhere, someone is peppering something."
      4: "A card soldier marches by, two by two with nobody."
      5: "Someone recites a lesson, and it comes out wrong."
      6: It is six o'clock. It has been six o'clock for some time.
      7: Something says "Off with his head!" a long way off.
      8: A door appears where there wasn't one.
  moral:
    name: The moral of that
    roll: d6
    rows:
      1: "Take care of the sense, and the sounds will take care of themselves."
      2: Birds of a feather flock together.
      3: "Oh, 'tis love, 'tis love, that makes the world go round!"
      4: "The more there is of mine, the less there is of yours."
      5: Be what you would seem to be.
      6: "Everything's got a moral, if only you can find it."
---
Answers what the adventure doesn't say, in Wonderland's own way.

## Fate question
Ask the players for a yes-or-no question and how likely a yes is. Roll `answer`: +1 if likely, −1 if
unlikely. Say the answer as a Wonderland creature would: sideways, and literally.

## Something curious
When the table is stuck, or a scene has gone quiet, roll `whim`.

## A moral
When the Duchess (or anyone) needs a moral, roll `moral`. The morals are hers, from chapter IX.
