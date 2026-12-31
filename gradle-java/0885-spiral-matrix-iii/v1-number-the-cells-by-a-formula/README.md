# 885. Spiral Matrix III — v1: Number the cells by a formula

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix-iii/)

## Problem

Start at `(rStart, cStart)` in a grid, facing east, and walk in a clockwise spiral, also outside the grid. Return all cells of the grid in the order in which they are visited.

**Example**
```
rows = 1, cols = 4, start (0,0) → [[0,0],[0,1],[0,2],[0,3]]
```

**Constraints**
* `1 <= rows, cols <= 100`

## Approach: Number the cells by a formula

> Compute the place of each cell in the endless spiral and sort by it.

**Rings around the start.** A cell with the offset `(dr, dc)` lies in ring `k = max(|dr|, |dc|)`. The inner rings hold `(2k - 1)²` cells. Within ring `k`, the way goes down the right side, along the bottom, up the left side and along the top; each side has `2k` cells. This gives a unique number for each cell. Sorting the cells of the grid by this number gives the order, without walking outside.

* Time: **O(rows · cols · log(rows · cols))** — sorting all cells.
* Space: **O(rows · cols)** — the sorted list of cells.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0885/v1/SpiralWalk.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0885/v1/SpiralWalkTest.java` | JUnit 6 tests |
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

* [v2-walk-the-full-spiral](../v2-walk-the-full-spiral/README.md): Walk the full spiral (`O(max(rows, cols)²)` time, `O(1)` space)
