# 1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)

## Problem

The cities `0 … n-1` are connected by roads with lengths. Return the city from which the fewest other cities can be reached within `distanceThreshold`; on a tie, the largest number.

**Example**
```
n = 4, [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], threshold 4 → 3
```

**Constraints**
* `2 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dijkstra-from-each-city](v1-dijkstra-from-each-city/README.md) | Dijkstra from each city | `O(n · m · log n)` | `O(n + m)` | [▶ animation](v1-dijkstra-from-each-city/animation/index.html) |
| [v2-floyd-warshall](v2-floyd-warshall/README.md) | Floyd–Warshall | `O(n³)` | `O(n²)` | [▶ animation](v2-floyd-warshall/animation/index.html) |
