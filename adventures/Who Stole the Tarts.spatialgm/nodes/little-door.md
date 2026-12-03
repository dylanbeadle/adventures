---
name: The little door
room: Curtain Nook
choices:
  - go through into the garden:
        if: "holding golden-key and party.condition.small and visited the-rabbits-errand"
        then:
          - { door: AD18, to: open }
        goto: the-garden-gate
        else: too-big-too-small
  - "look through, key in hand and Small":
        if: "holding golden-key and party.condition.small and not visited the-rabbits-errand"
        once: true
        goto: little-door-a-glimpse
  - back to the glass table: long-hall
---
Behind the curtain, a little door about fifteen inches high. Through it, along a passage not much
larger than a rat-hole: the loveliest garden you ever saw, all bright flowers and cool fountains.

## GM
A party that holds the key and is Small sees the garden (`little-door-a-glimpse`, a minute back and
a thread). Otherwise, until the heroes have run the White Rabbit’s errand, the door can’t be managed: too big or too small, the key in the wrong place, and someone cries
(`too-big-too-small`), which brings the Rabbit pattering back. That is the book’s order. In practice
the heroes come back to this door only through the door in the tree at the tea-party (`back-in-the-hall`).
