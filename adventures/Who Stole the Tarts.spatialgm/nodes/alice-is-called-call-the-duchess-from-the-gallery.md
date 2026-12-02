---
name: Call the Duchess from the gallery
enter:
  - if: "motive and not has record motive"
    then:
      - add: { list: record, entry: motive }
      - { adjust: verdict, by: 1 }
choices:
  - back: alice-is-called
---
The Duchess stands up, digs her chin into the air, and tells the court exactly why she boxed the Queen’s ears. And the moral of that is, she says, and sits down.
