# 993. Cousins in Binary Tree — v2: Level by level

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cousins-in-binary-tree/)

## Problem

Two nodes are cousins if they have the same depth but different parents. All values are different. Return whether the nodes with the values `x` and `y` are cousins.

**Example**
```
[1,2,3,4], x = 4, y = 3             → false
[1,2,3,null,4,null,5], x = 5, y = 4 → true
[1,2,3,null,4], x = 2, y = 3        → false
```

**Constraints**
* `2` to `100` nodes

## Approach: Level by level

> Cousins appear in the same level but not as children of the same node.

**Breadth-first search.** For each node, check whether its two children are exactly `x` and `y`: then they are siblings. At the end of a level, both must have been found, or none; if only one was, the depths differ.

* Time: **O(n)** — each node at most once.
* Space: **O(n)** — the widest level.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0993/v2/CousinsInTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0993/v2/CousinsInTreeTest.java` | JUnit 6 tests |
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

* [v1-depth-and-parent-of-both](../v1-depth-and-parent-of-both/README.md): Depth and parent of both (`O(n)` time, `O(h)` space)
