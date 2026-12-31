# 814. Binary Tree Pruning — v2: Prune from below

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-pruning/)

## Problem

Remove every subtree that contains no 1 and return the root (or `null`).

**Example**
```
[1,null,0,0,1]      → [1,null,0,null,1]
[1,0,1,0,0,0,1]     → [1,null,1,null,1]
[1,1,0,1,1,0,1,0]   → [1,1,0,1,1,null,1]
```

**Constraints**
* up to `200` nodes with values 0 and 1

## Approach: Prune from below

> After both children are pruned, a node can go if it is a leaf with 0.

**Post-order.** A pruned child is either `null` or contains a 1. So the subtree of a node contains a 1 exactly if the node has the value 1 or still has a child.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0814/v2/PruneTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0814/v2/PruneTreeTest.java` | JUnit 6 tests |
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

* [v1-search-for-a-1-at-each-node](../v1-search-for-a-1-at-each-node/README.md): Search for a 1 at each node (`O(n · h)` time, `O(h)` space)
