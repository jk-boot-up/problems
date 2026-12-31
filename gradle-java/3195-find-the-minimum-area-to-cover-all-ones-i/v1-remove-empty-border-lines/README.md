# 3195. Find the Minimum Area to Cover All Ones I — v1: Remove empty border lines

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i/)

## Problem

Return the smallest area of a rectangle with horizontal and vertical sides that contains all ones of the binary grid. There is at least one 1.

**Example**
```
[[0,1,0],[1,0,1]] → 6
[[1,0],[0,0]]     → 1
```

**Constraints**
* up to `1000 × 1000` cells

## Approach: Remove empty border lines

> Shrink the grid from all four sides until each side touches a one.

**From outside to inside.** Remove empty rows at the top and the bottom, then empty columns at the left and the right. With many ones near the border, only a few cells are read.

* Time: **O(m · n)** — each cell at most twice.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3195/v1/AreaCoveringOnes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3195/v1/AreaCoveringOnesTest.java` | JUnit 6 tests |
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

* [v2-bounding-box](../v2-bounding-box/README.md): Bounding box (`O(m · n)` time, `O(1)` space)
