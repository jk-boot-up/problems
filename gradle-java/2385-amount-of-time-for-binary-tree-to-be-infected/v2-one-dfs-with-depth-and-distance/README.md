# 2385. Amount of Time for Binary Tree to Be Infected — v2: One DFS with depth and distance

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/)

## Problem

In a binary tree with unique values an infection starts at the node `start`. Every minute it spreads to all neighbours (children and parent). Return the minutes until the whole tree is infected.

**Example**
```
[1,5,3,null,4,10,6,9,2], start = 3 → 4
[1], start = 1                     → 0
```

**Constraints**
* up to `10^5` nodes

## Approach: One DFS with depth and distance

> Each node either knows how far below it the start lies, or how deep its clean subtree is; combine both on the way up.

**Depth or negative distance.** The function returns the depth of a subtree without the start, and a negative number `-(d + 1)` if the start is `d` edges below. At an ancestor of the start, the other subtree of depth `h` is fully infected after `d + 1 + h`
minutes, with `d` measured from the child. At the start itself, the time is its own depth.

* Time: **O(n)** — every node once.
* Space: **O(h)** — recursion depth, the height of the tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2385/v2/TreeInfectionTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2385/v2/TreeInfectionTimeTest.java` | JUnit 6 tests |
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

* [v1-turn-the-tree-into-a-graph-and-run-bfs](../v1-turn-the-tree-into-a-graph-and-run-bfs/README.md): Turn the tree into a graph and run BFS (`O(n)` time, `O(n)` space)
