# 54. Spiral Matrix — v1: Walk and turn at obstacles

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix/)

## Problem

Given an `m × n` matrix, return all of its elements in **spiral order** (clockwise, starting at the top-left).

**Example 1**
```
Input:  [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2**
```
Input:  [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

**Constraints**
* `1 <= m, n <= 10`, `-100 <= matrix[i][j] <= 100`

## Approach: Walk and turn at obstacles

> Go straight on until the border or a visited cell, then turn right.

**Simulation with marks.** The direction `(dr, dc)` becomes `(dc, -dr)` after a right turn. Before each step, look at the next cell; if it is outside or already visited, turn first.

* Time: **O(m · n)** — one step per cell.
* Space: **O(m · n)** — the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0054/v1/SpiralMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0054/v1/SpiralMatrixTest.java` | JUnit 6 tests |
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

* [v2-shrinking-boundaries](../v2-shrinking-boundaries/README.md): Shrinking boundaries (`O(m·n)` time, `O(1)` space)
