---
name: Hide the gardeners in the flower-pot
enter:
  - hide: Two
  - hide: Five
  - hide: Seven
  - if: "not gardeners"
    then:
      - { set: gardeners, to: 1 }
      - { adjust: allies, by: 1 }
choices:
  - back: the-procession
---
You shan’t be beheaded! The three soldiers wander about looking for them, and march off. Their heads are gone, if it please your Majesty!
