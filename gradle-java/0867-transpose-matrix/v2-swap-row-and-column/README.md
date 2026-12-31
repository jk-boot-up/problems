# 867. Transpose Matrix — v2: Swap row and column

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/transpose-matrix/)

## Problem

Return the transpose of `matrix`: rows become columns.

**Example**
```
[[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
```

**Constraints**
* `1 <= m * n <= 10^5`

## Approach: Swap row and column

> The element at row r and column c moves to row c and column r.

**New matrix.** The result has `n` rows and `m` columns. Copy each element to its mirrored place.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0867/v2/TransposeMatrix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0867/v2/TransposeMatrixTest.java` | JUnit 6 tests |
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

* [v1-block-by-block](../v1-block-by-block/README.md): Block by block (`O(m · n)` time, `O(1)` space)
