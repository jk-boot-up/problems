# 1329. Sort the Matrix Diagonally — v2: Counting sort per diagonal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-the-matrix-diagonally/)

## Problem

Sort each diagonal of the matrix, from the upper left to the lower right, in ascending order. Return the matrix.

**Example**
```
[[3,3,1,1],[2,2,1,2],[1,1,1,2]] → [[1,1,1,1],[1,2,2,2],[1,2,3,3]]
```

**Constraints**
* up to `100 × 100` values from `1` to `100`

## Approach: Counting sort per diagonal

> All values are between 1 and 100, so each diagonal can be sorted by counting.

**One diagonal after the other.** Diagonals begin in the first row or the first column. Go down the diagonal and count the values, then go down again and write them in ascending order.

* Time: **O(m · n)** — two passes per diagonal, plus 100 counters each.
* Space: **O(1)** — 101 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1329/v2/DiagonalSort.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1329/v2/DiagonalSortTest.java` | JUnit 6 tests |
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

* [v1-collect-all-diagonals](../v1-collect-all-diagonals/README.md): Collect all diagonals (`O(m · n · log min(m, n))` time, `O(m · n)` space)
