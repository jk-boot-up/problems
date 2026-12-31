# 102. Binary Tree Level Order Traversal — v1: Recursion with depth

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/)

## Problem

Return the level-order traversal of a binary tree's values: left to right, level by level, as a list of lists.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`

## Approach: Recursion with depth

> Pass the depth along and append each value to the list of its level.

**Depth-first search.** The left subtree is visited before the right one, so the values of each level arrive from left to right. If a depth is reached for the first time, a new list is created.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth, up to `n` for a chain.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0102/v1/LevelOrderTraversal.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0102/v1/LevelOrderTraversalTest.java` | JUnit 6 tests |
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

* [v2-queue-level-by-level](../v2-queue-level-by-level/README.md): Queue, level by level (`O(n)` time, `O(w)` space)
