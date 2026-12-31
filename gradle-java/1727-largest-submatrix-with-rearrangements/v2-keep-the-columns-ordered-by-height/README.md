# 1727. Largest Submatrix With Rearrangements — v2: Keep the columns ordered by height

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-submatrix-with-rearrangements/)

## Problem

The columns of a binary matrix may be put into any order. Return the largest area of a rectangle that contains only ones.

**Example**
```
[[0,0,1],[1,1,1],[1,0,1]] → 4
[[1,0,1,0,1]]             → 3
[[1,1,0],[1,0,1]]         → 2
```

**Constraints**
* `1 <= m * n <= 10^5`

## Approach: Keep the columns ordered by height

> Columns whose run of ones goes on stay in front, in their old order.

**Heights in falling order without sorting.** The height of a cell is the number of ones directly above, including itself. In a row, the `k` highest columns form a rectangle with the smallest of these heights. From one row to the next, all surviving columns grow by one, so their order stays the same; columns with a new run of height 1 follow at the end. So the list of columns can be rebuilt in linear time.

* Time: **O(m · n)** — two passes per row.
* Space: **O(n)** — the column list with heights.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1727/v2/LargestRearrangedSubmatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1727/v2/LargestRearrangedSubmatrixTest.java` | JUnit 6 tests |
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

* [v1-sort-the-heights-of-each-row](../v1-sort-the-heights-of-each-row/README.md): Sort the heights of each row (`O(m · n log n)` time, `O(n)` space)
