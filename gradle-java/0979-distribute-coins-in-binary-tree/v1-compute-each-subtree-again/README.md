# 979. Distribute Coins in Binary Tree — v1: Compute each subtree again

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-coins-in-binary-tree/)

## Problem

A binary tree has `n` nodes and `n` coins in total (`node.val` coins on each node). One move sends one coin across one edge. Return the
fewest moves so that every node has exactly one coin.

**Example**
```
[3,0,0] → 2
[0,3,0] → 3
```

**Constraints**
* `1 <= n <= 100`

## Approach: Compute each subtree again

> For every edge, count the nodes and the coins below it.

**One edge at a time.** A subtree with `k` nodes and `c` coins must send or receive exactly `|c - k|` coins over the edge to its parent. The sum over all edges is the number of moves. Here, each subtree is counted from scratch.

* Time: **O(n · h)** — each node is counted once for every ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0979/v1/DistributeCoins.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0979/v1/DistributeCoinsTest.java` | JUnit 6 tests |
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

* [v2-post-order-surplus](../v2-post-order-surplus/README.md): Post-order surplus (`O(n)` time, `O(h)` space)
