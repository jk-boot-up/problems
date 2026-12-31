# 1886. Determine Whether Matrix Can Be Obtained By Rotation — v1: Rotate and compare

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

## Approach: Rotate and compare

> Build the rotated matrix up to three times.

**Simulation.** Compare, then rotate by 90 degrees, four times in total.

* Time: **O(n²)** — four rounds over all cells.
* Space: **O(n²)** — the rotated copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1886/v1/MatrixRotation.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1886/v1/MatrixRotationTest.java` | JUnit 6 tests |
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

* [v2-four-comparisons-at-once](../v2-four-comparisons-at-once/README.md): Four comparisons at once (`O(n²)` time, `O(1)` space)
