# 836. Rectangle Overlap — v1: Compute the common rectangle

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rectangle-overlap/)

## Problem

A rectangle is `[x1, y1, x2, y2]` with the lower left and the upper right corner. Return whether the two rectangles share a positive area.

**Example**
```
[0,0,2,2], [1,1,3,3] → true
[0,0,1,1], [1,0,2,1] → false   (only an edge)
[0,0,1,1], [2,2,3,3] → false
```

**Constraints**
* coordinates from `-10^9` to `10^9`

## Approach: Compute the common rectangle

> The intersection goes from the larger start to the smaller end.

**Width and height.** The common part has the width `min(x2) - max(x1)` and the height `min(y2) - max(y1)`. Both must be positive. This version also delivers the overlapping area if it is needed.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0836/v1/RectangleOverlap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0836/v1/RectangleOverlapTest.java` | JUnit 6 tests |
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

* [v2-overlap-in-both-directions](../v2-overlap-in-both-directions/README.md): Overlap in both directions (`O(1)` time, `O(1)` space)
