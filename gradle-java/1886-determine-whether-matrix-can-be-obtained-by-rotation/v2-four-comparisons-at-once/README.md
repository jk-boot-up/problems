# 1886. Determine Whether Matrix Can Be Obtained By Rotation — v2: Four comparisons at once

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/)

## Problem

Return whether the binary matrix `mat` becomes equal to `target` by rotating it by 0, 90, 180 or 270 degrees.

**Example**
```
[[0,1],[1,0]], [[1,0],[0,1]] → true
[[0,1],[1,1]], [[1,0],[0,1]] → false
```

**Constraints**
* `1 <= n <= 10`

## Approach: Four comparisons at once

> Compute the target place of each cell for all four rotations in a single pass.

**Index formulas.** Turning clockwise, the cell `(r, c)` goes to `(c, n-1-r)`, then to `(n-1-r, n-1-c)`, then to `(n-1-c, r)`. One flag per rotation stays true as long as no cell contradicts it.

* Time: **O(n²)** — four comparisons per cell.
* Space: **O(1)** — four flags.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1886/v2/MatrixRotation.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1886/v2/MatrixRotationTest.java` | JUnit 6 tests |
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

* [v1-rotate-and-compare](../v1-rotate-and-compare/README.md): Rotate and compare (`O(n²)` time, `O(n²)` space)
