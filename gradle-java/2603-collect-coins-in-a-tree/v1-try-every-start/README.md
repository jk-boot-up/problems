# 2603. Collect Coins in a Tree — v1: Try every start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/collect-coins-in-a-tree/)

## Problem

In a tree, node `i` has a coin if `coins[i] == 1`. Starting at any node, you can collect all coins within distance 2 of where you stand, or move along an edge. Return the fewest edges you must walk
(repeats count) to collect every coin and return to the start.

**Example**
```
coins = [1,0,0,0,0,1], edges = 0-1-2-3-4-5                              → 2
coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]] → 2
```

**Constraints**
* `1 <= n <= 3 * 10^4`

## Approach: Try every start

> Root the tree at every node, count the edges that must be walked, and take the cheapest root.

**Depth decides.** Root the tree at each start. An edge to a child must be walked exactly if the child's subtree contains a coin at depth 2 or more below the child, because coins closer than that can be
collected from the parent's side. Count those edges twice and take the minimum over all roots.

* Time: **O(n²)** — one traversal per root.
* Space: **O(n)** — recursion and adjacency.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2603/v1/CollectCoinsInTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2603/v1/CollectCoinsInTreeTest.java` | JUnit 6 tests |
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

* [v2-trim-leaves-twice](../v2-trim-leaves-twice/README.md): Trim leaves twice (`O(n)` time, `O(n)` space)
