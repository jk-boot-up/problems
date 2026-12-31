# 566. Reshape the Matrix — v1: Put everything into one row

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reshape-the-matrix/)

## Problem

Reshape an `m × n` matrix into `r × c`, filling row by row in the original row-major order. If `r × c != m × n`, return the original matrix.

**Example**
```
mat = [[1,2],[3,4]], r = 1, c = 4 → [[1,2,3,4]]
mat = [[1,2],[3,4]], r = 2, c = 4 → [[1,2],[3,4]]
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: Put everything into one row

> Write the matrix into a flat array and cut it into new rows.

**Two steps.** The flat array has the reading order of the old matrix. Each new row is a part of length `c`. The index formula of the next version makes the array unnecessary.

* Time: **O(m · n)** — each number is copied twice.
* Space: **O(m · n)** — flat array and result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0566/v1/ReshapeMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0566/v1/ReshapeMatrixTest.java` | JUnit 6 tests |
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

* [v2-row-major-index-mapping](../v2-row-major-index-mapping/README.md): Row-major index mapping (`O(m·n)` time, `O(m·n)` space)
