# 3607. Power Grid Maintenance — v2: Grid lists with moving pointers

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

## Approach: Grid lists with moving pointers

> Stations only go offline, so a pointer into the sorted list of each grid never has to go back.

**Union find plus sorted members.** Find the grids with union find. Adding the stations in increasing order gives a sorted list per grid. For a check of an offline station, move the pointer of the grid past all offline stations; the next one is the answer. As no station ever returns, each is passed only once.

* Time: **O((c + n) log c + q)** — unions with path halving; all pointer moves together are O(c).
* Space: **O(c)** — parents, lists and pointers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3607/v2/PowerGridMaintenance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3607/v2/PowerGridMaintenanceTest.java` | JUnit 6 tests |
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

* [v1-search-the-grid-for-each-check](../v1-search-the-grid-for-each-check/README.md): Search the grid for each check (`O(q · (c + n))` time, `O(c + n)` space)
