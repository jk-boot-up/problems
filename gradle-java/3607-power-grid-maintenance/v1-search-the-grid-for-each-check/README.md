# 3607. Power Grid Maintenance — v1: Search the grid for each check

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-grid-maintenance/)

## Problem

Stations `1` to `c` are joined by cables into grids and all start online. Query `[2, x]` takes station `x` offline (cables stay). Query `[1, x]` asks who handles a check of `x`: `x` itself if online, otherwise the online station with the smallest number in its grid, or -1. Return the answers of all queries of type 1.

**Example**
```
c = 5, connections = [[1,2],[2,3],[3,4],[4,5]], queries = [[1,3],[2,1],[1,1],[2,2],[1,2]] → [3,2,3]
c = 3, connections = [], queries = [[1,1],[2,1],[1,1]]                                     → [1,-1]
```

**Constraints**
* `c, n <= 10^5`, up to `2 * 10^5` queries

## Approach: Search the grid for each check

> Run a breadth-first search over the cables whenever the station is offline.

**Search on demand.** From the offline station, visit its whole grid (cables of offline stations still connect) and take the smallest online number.

* Time: **O(q · (c + n))** — a search per check.
* Space: **O(c + n)** — neighbour lists, queue and marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3607/v1/PowerGridMaintenance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3607/v1/PowerGridMaintenanceTest.java` | JUnit 6 tests |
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

* [v2-grid-lists-with-moving-pointers](../v2-grid-lists-with-moving-pointers/README.md): Grid lists with moving pointers (`O((c + n) log c + q)` time, `O(c)` space)
