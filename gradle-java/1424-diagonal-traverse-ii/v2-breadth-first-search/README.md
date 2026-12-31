# 1424. Diagonal Traverse II — v2: Breadth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/diagonal-traverse-ii/)

## Problem

Given a jagged 2-D list `nums` (rows may have different lengths), return all elements in diagonal order: anti-diagonals `i + j = 0, 1, 2,
…`, each read from bottom-left to top-right.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,4,2,7,5,3,8,6,9]
[[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16]] → [1,6,2,8,7,3,9,4,12,10,5,13,11,14,15,16]
```

**Constraints**
* Up to `10^5` elements in total

## Approach: Breadth-first search

> Walk from the first cell down and to the right.

**Without buckets.** From a cell in the first column, the cell below is added first; from every cell, its right neighbour follows. So the queue delivers the diagonals one after the other, each from bottom left to top right. No cell is added twice.

* Time: **O(N)** — for `N` numbers in total.
* Space: **O(d)** — the queue holds about one diagonal; up to `N`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1424/v2/DiagonalTraverseII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1424/v2/DiagonalTraverseIITest.java` | JUnit 6 tests |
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

* [v1-buckets-by-i-j](../v1-buckets-by-i-j/README.md): Buckets by i + j (`O(N)` time, `O(N)` space)
