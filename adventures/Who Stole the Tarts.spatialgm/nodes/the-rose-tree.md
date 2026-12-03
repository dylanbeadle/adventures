---
name: Painting the roses red
room: Rose Walk
choices:
  - ask why they are painting the roses: { goto: the-rose-tree-ask-why-they-are-painting-the-roses }
  - the Queen! the Queen!: the-procession
tasks:
  - ask Seven about the onions:
        once: true
        test: { attribute: manners, difficulty: 12 }
        pass:
          text: "Tulip-roots instead of onions, for the Duchess’s cook, on a summer day, says Seven. And who should be at the kitchen door but the Knave, with a dish under a cloth! I said good morning. He said nothing."
          then:
            - if: "not carried"
              then:
                - { set: carried, to: 1 }
                - add:
                      list: clues
                      entry: Seven met the Knave at the Duchess’s kitchen door with a covered dish
              else:
                - add:
                      list: threads
                      entry: Seven will swear at court that he saw the Knave; call the gardeners and the Queen’s temper cools
        fail:
          text: "That’s none of YOUR business! says Seven; and when Five blames him for the paint, That’s right, Five! Always lay the blame on others! Five, sulking, says ask the Pigeon, she was up the tree."
          then:
            - add: { list: threads, entry: Five says ask the Pigeon in the wood }
---
A large rose-tree stands near the entrance of the garden. The roses growing on it are white, but three
gardeners are at it, busily painting them red. “Look out now, Five! Don’t go splashing paint over me
like that!” “I couldn’t help it. Seven jogged my elbow.”

## GM
The gardeners (Two, Five and Seven) are cards. Seven was sentenced for bringing the cook tulip-roots
instead of onions; asked about it, he gives the fact **carried**. Then Five cries “The Queen! The
Queen!” and they throw themselves flat on their faces.
