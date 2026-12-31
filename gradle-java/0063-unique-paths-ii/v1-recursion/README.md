# 63. Unique Paths II — v1: Recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths-ii/)

## Problem

A robot starts at the top-left of an `m × n` grid and moves only **right** or **down** to the bottom-right. Cells with `1` are
obstacles. Return the number of unique paths (it fits in 32 bits).

**Example**
```
[[0,0,0],
 [0,1,0],
 [0,0,0]] → 2
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: Recursion

> Add the ways from the cell above and from the cell on the left.

**Direct translation.** An obstacle or a cell outside of the grid has no way. The start has exactly one. The same cells are computed for every way that leads through them.

* Time: **O(2^(m+n))** — two calls per cell.
* Space: **O(m + n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0063/v1/UniquePathsII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0063/v1/UniquePathsIITest.java` | JUnit 6 tests |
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

* [v2-one-rolling-row](../v2-one-rolling-row/README.md): One rolling row (`O(m·n)` time, `O(n)` space)
