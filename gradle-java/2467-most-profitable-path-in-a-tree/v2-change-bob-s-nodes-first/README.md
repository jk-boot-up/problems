# 2467. Most Profitable Path in a Tree — v2: Change Bob's nodes first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-profitable-path-in-a-tree/)

## Problem

Alice starts at node 0 and goes to some leaf, Bob starts at `bob` and goes to node 0, one edge per second each. Whoever opens the gate of a node first gets `amount` (or pays it, if negative); if both arrive together, they share it. Return Alice's highest possible income.

**Example**
```
edges = [[0,1],[1,2],[1,3],[3,4]], bob = 3, amount = [-2,4,2,-4,6] → 6
edges = [[0,1]], bob = 1, amount = [-7280,2350]                    → -7280
```

**Constraints**
* `2 <= n <= 10^5`, all amounts are even

## Approach: Change Bob's nodes first

> Bob's way is fixed; after adjusting the amounts on it, Alice looks for the best leaf.

**Compare times.** Alice reaches a node after `depth` seconds. On Bob's way up, a node he reaches earlier is worth 0 for her, at the same time half, and later nothing changes. After that, go through the nodes from the root down, add the income of the parent, and take the best leaf.

* Time: **O(n)** — one search, Bob's way and one pass.
* Space: **O(n)** — adjacency lists and arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2467/v2/MostProfitablePath.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2467/v2/MostProfitablePathTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-follow-each-leaf-upwards](../v1-follow-each-leaf-upwards/README.md): Follow each leaf upwards (`O(n · h)` time, `O(n)` space)
