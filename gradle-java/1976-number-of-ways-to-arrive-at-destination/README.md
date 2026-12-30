# 1976. Number of Ways to Arrive at Destination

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-floyd-warshall-with-counters](v1-floyd-warshall-with-counters/README.md) | Floyd-Warshall with counters | `O(n³)` | `O(n²)` | [▶ animation](v1-floyd-warshall-with-counters/animation/index.html) |
| [v2-dijkstra-with-counters](v2-dijkstra-with-counters/README.md) | Dijkstra with counters | `O(e log e)` | `O(n + e)` | [▶ animation](v2-dijkstra-with-counters/animation/index.html) |
