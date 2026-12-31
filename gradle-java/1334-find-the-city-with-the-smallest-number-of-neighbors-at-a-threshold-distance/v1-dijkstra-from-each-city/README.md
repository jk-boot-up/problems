# 1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance — v1: Dijkstra from each city

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)

## Problem

The cities `0 … n-1` are connected by roads with lengths. Return the city from which the fewest other cities can be reached within `distanceThreshold`; on a tie, the largest number.

**Example**
```
n = 4, [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], threshold 4 → 3
```

**Constraints**
* `2 <= n <= 100`

## Approach: Dijkstra from each city

> Search from every city and stop at the threshold.

**Priority queue.** Always take the nearest city that is still open. Distances above the threshold are never needed, so these ways are not followed. This is good for sparse graphs or small thresholds.

* Time: **O(n · m · log n)** — one search per city; O(n³ log n) if all pairs are connected.
* Space: **O(n + m)** — lists, distances and queue; with many roads O(n²).

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1334/v1/CityWithFewestNeighbors.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1334/v1/CityWithFewestNeighborsTest.java` | JUnit 6 tests |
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

* [v2-floyd-warshall](../v2-floyd-warshall/README.md): Floyd–Warshall (`O(n³)` time, `O(n²)` space)
