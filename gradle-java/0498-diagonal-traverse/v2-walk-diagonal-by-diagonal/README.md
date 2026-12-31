# 498. Diagonal Traverse — v2: Walk diagonal by diagonal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/diagonal-traverse/)

## Problem

Return all elements of an `m x n` matrix in diagonal order: start at the top-left, go up-right along the first diagonal, down-left along the next, and so on.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,2,4,7,5,3,6,8,9]
[[1,2],[3,4]]             → [1,2,3,4]
```

**Constraints**
* `1 <= m * n <= 10^4`

## Approach: Walk diagonal by diagonal

> All cells of a diagonal share r + c; even diagonals go up, odd ones go down.

**Compute each diagonal's start.** On diagonal `d = r + c`, going up starts at the lowest possible row `min(d, m - 1)`; going down starts at the highest possible row `max(0, d - n + 1)`. Walk until the border is crossed.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)** — besides the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0498/v2/DiagonalTraverse.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0498/v2/DiagonalTraverseTest.java` | JUnit 6 tests |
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

* [v1-group-cells-by-r-c](../v1-group-cells-by-r-c/README.md): Group cells by r + c (`O(m · n)` time, `O(m · n)` space)
