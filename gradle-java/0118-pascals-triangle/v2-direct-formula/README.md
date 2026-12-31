# 118. Pascal's Triangle — v2: Direct formula

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pascals-triangle/)

## Problem

Return the first `numRows` rows of Pascal's triangle.

**Example**
```
numRows = 5 → [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**Constraints**
* `1 <= numRows <= 30`

## Approach: Direct formula

> Compute each entry from its left neighbour in the same row.

**Binomial coefficients.** Entry `k` in row `n` is `C(n, k)`, and `C(n, k) = C(n, k-1) · (n - k + 1) / k`. The division always comes out even. No previous row is needed, so a single row can also be computed alone.

* Time: **O(n²)** — one step per entry.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0118/v2/PascalsTriangle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0118/v2/PascalsTriangleTest.java` | JUnit 6 tests |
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

* [v1-row-by-row](../v1-row-by-row/README.md): Row by row (`O(n²)` time, `O(1)` space)
