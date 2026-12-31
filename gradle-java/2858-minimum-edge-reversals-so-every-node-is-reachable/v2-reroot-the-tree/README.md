# 2858. Minimum Edge Reversals So Every Node Is Reachable — v2: Reroot the tree

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-edge-reversals-so-every-node-is-reachable/)

## Problem

A directed graph with `n` nodes would be a tree if its edges had no direction. For every node `i` on its own, return the minimum number of edges to reverse so that all nodes can be reached from `i`.

**Example**
```
n = 4, [[2,0],[2,1],[1,3]] → [1,1,0,2]
n = 3, [[1,2],[2,0]]       → [2,0,1]
```

**Constraints**
* `2 <= n <= 10^5`

## Approach: Reroot the tree

> Count reversals for one root; moving the root over an edge changes the count by exactly one.

**Rerooting.** With root 0, every edge must point away from the root; those that do not cost 1. If the root moves from `u` to its neighbour `v`, only the edge between them changes its role: if it is `u → v` it now points the wrong way (+1), otherwise it is
now right (−1).

* Time: **O(n)** — two walks over the tree.
* Space: **O(n)** — adjacency and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2858/v2/MinEdgeReversals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2858/v2/MinEdgeReversalsTest.java` | JUnit 6 tests |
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

* [v1-one-search-per-node](../v1-one-search-per-node/README.md): One search per node (`O(n²)` time, `O(n)` space)
