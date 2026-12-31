# 1976. Number of Ways to Arrive at Destination — v2: Dijkstra with counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/)

## Problem

`roads[i] = [u, v, time]` are roads in both directions between `n` intersections. Return in how many ways one can travel from 0 to `n - 1` in the shortest possible time, modulo `10^9 + 7`.

**Example**
```
n = 7, roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]] → 4
n = 2, roads = [[1,0,10]] → 1
```

**Constraints**
* `1 <= n <= 200`, times up to `10^9`

## Approach: Dijkstra with counters

> When a node is reached equally fast in another way, add the number of ways.

**Count along the way.** Dijkstra finishes the nodes in the order of their distance. For each edge: a shorter time replaces both time and number of ways; an equal time adds the ways of the current node. All times are positive, so the counter of a node is final when it is taken from the heap.

* Time: **O(e log e)** — heap operations for `e` roads.
* Space: **O(n + e)** — adjacency lists and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1976/v2/CountShortestPaths.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1976/v2/CountShortestPathsTest.java` | JUnit 6 tests |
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

* [v1-floyd-warshall-with-counters](../v1-floyd-warshall-with-counters/README.md): Floyd-Warshall with counters (`O(n³)` time, `O(n²)` space)
