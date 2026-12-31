# 2812. Find the Safest Path in a Grid — v1: Lower the limit step by step

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-safest-path-in-a-grid/)

## Problem

In an `n x n` grid, 1 marks a thief. The safeness of a path from the top-left to the bottom-right is the smallest Manhattan distance from any of its cells to any thief. Return the largest possible safeness.

**Example**
```
[[1,0,0],[0,0,0],[0,0,1]]                     → 0
[[0,0,1],[0,0,0],[0,0,0]]                     → 2
[[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]     → 2
```

**Constraints**
* `1 <= n <= 400`, at least one thief

## Approach: Lower the limit step by step

> Demand a safeness, search for a path, and accept the first demand that works.

**Try each limit.** With all distances known, start with the largest possible value and look for a path that uses only cells of at least this distance. If there is none, lower the limit by one.

* Time: **O(n³)** — up to 2n limits with a search of O(n²).
* Space: **O(n²)** — distances and visited marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2812/v1/SafestPathInGrid.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2812/v1/SafestPathInGridTest.java` | JUnit 6 tests |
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

* [v2-distance-map-and-widest-path](../v2-distance-map-and-widest-path/README.md): Distance map and widest path (`O(n² log n)` time, `O(n²)` space)
