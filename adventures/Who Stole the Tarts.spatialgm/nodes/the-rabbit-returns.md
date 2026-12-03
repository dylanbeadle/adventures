---
name: The White Rabbit returns
room: The Long Hall
enter:
  - if: "not visited the-rabbit-returns"
    then:
      - { place: [white-rabbit], near: party }
      - handout: royal-summons
      - add:
            list: threads
            entry: Find out what happened to the Queen’s tarts before the trial
choices:
  - pick up the fan and the gloves:
        then:
          - { give: fan, to: party }
  - "fan yourself, it’s very hot":
        goto: the-rabbit-returns-fan-yourself-it-s-very-hot
  - follow him into the dark: pool-of-tears
---
A little pattering of feet. The White Rabbit comes back, splendidly dressed, with a pair of white kid
gloves in one hand and a large fan in the other, muttering “Oh! the Duchess, the Duchess! Oh! won’t
she be savage if I’ve kept her waiting!” When someone speaks to him he starts violently, drops the
gloves, the fan and a paper with a royal seal, and skurries away into the darkness.

## GM
The paper is the royal summons: the Knave of Hearts is to be tried today for the tarts, and anyone who
knows anything must give evidence. Tell the players the stakes now: the trial starts when the Rabbit’s
watch runs out (**Late**, 0 to 8), and every place they visit costs time. The fan makes whoever fans themselves Small, shrinking until they
drop it (this is how most tables end up in the pool). Then: splash.
