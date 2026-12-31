# 59. Spiral Matrix II — v1: Turn at obstacles

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix-ii/)

## Problem

Generate an `n × n` matrix filled with `1 .. n²` in clockwise spiral order.

**Example**
```
n = 3 → [[1,2,3],[8,9,4],[7,6,5]]
```

**Constraints**
* `1 <= n <= 20`

## Approach: Turn at obstacles

> Walk straight on and turn right if the next cell is taken.

**Simulation.** Four directions stand in order. Before each step, look at the next cell; if it is outside or not 0 any more, take the next direction. The matrix itself shows which cells are taken.

* Time: **O(n²)** — one step per cell.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0059/v1/SpiralMatrixII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0059/v1/SpiralMatrixIITest.java` | JUnit 6 tests |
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

* [v2-shrinking-boundaries](../v2-shrinking-boundaries/README.md): Shrinking boundaries (`O(n²)` time, `O(1)` space)
