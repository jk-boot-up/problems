# 542. 01 Matrix — v3: Two sweeps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/01-matrix/)

## Problem

For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0

## Approach: Two sweeps

> The nearest 0 is reached through a neighbour: look up and left first, then down and right.

**Dynamic programming in two directions.** A shortest way to a 0 never needs to zigzag: some shortest path only uses one vertical and one horizontal direction. The first sweep takes the distance from the upper and left neighbours, the second from the lower and right ones.

* Time: **O(m · n)** — two passes.
* Space: **O(1)** — besides the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0542/v3/ZeroOneMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0542/v3/ZeroOneMatrixTest.java` | JUnit 6 tests |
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

* [v1-search-from-each-cell](../v1-search-from-each-cell/README.md): Search from each cell (`O((m · n)²)` time, `O(m · n)` space)
* [v2-bfs-from-all-zeros](../v2-bfs-from-all-zeros/README.md): BFS from all zeros (`O(m · n)` time, `O(m · n)` space)
