# 542. 01 Matrix — v2: BFS from all zeros

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/01-matrix/)

## Problem

For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0

## Approach: BFS from all zeros

> Start with every 0 in the queue; the distance grows by one with each ring.

**Many sources.** Put all zeros in the queue with distance 0. The first time a cell is reached is along a shortest path to its nearest 0.

* Time: **O(m · n)** — each cell enters the queue once.
* Space: **O(m · n)** — the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0542/v2/ZeroOneMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0542/v2/ZeroOneMatrixTest.java` | JUnit 6 tests |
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
* [v3-two-sweeps](../v3-two-sweeps/README.md): Two sweeps (`O(m · n)` time, `O(1)` space)
