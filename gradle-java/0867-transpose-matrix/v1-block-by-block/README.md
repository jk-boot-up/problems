# 867. Transpose Matrix — v1: Block by block

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/transpose-matrix/)

## Problem

Return the transpose of `matrix`: rows become columns.

**Example**
```
[[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
```

**Constraints**
* `1 <= m * n <= 10^5`

## Approach: Block by block

> Copy small squares so that both matrices stay in the processor cache.

**Same work, better order.** Writing column by column jumps through the memory of a large result. Working in blocks of 32 × 32 touches only a few rows at a time, which is faster for big matrices.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0867/v1/TransposeMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0867/v1/TransposeMatrixTest.java` | JUnit 6 tests |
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

* [v2-swap-row-and-column](../v2-swap-row-and-column/README.md): Swap row and column (`O(m · n)` time, `O(1)` space)
