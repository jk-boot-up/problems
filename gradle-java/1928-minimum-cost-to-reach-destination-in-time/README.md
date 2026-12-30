# 1928. Minimum Cost to Reach Destination in Time

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-reach-destination-in-time/)

## Problem

Roads `[x, y, time]` connect cities. Passing a city `j` costs `passingFees[j]`, also for the start 0 and the destination `n - 1`. Return the smallest cost to get from 0 to `n - 1` within `maxTime` minutes, or -1.

**Example**
```
maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]],
fees = [5,1,2,20,20,3] → 11   (0, 1, 2, 5)
maxTime = 29, same map → 48   (0, 3, 4, 5)
```

**Constraints**
* `maxTime, n, edges.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-time](v1-dp-over-time/README.md) | DP over time | `O(T · E)` | `O(T · n)` | [▶ animation](v1-dp-over-time/animation/index.html) |
| [v2-dijkstra-by-cost-pruned-by-time](v2-dijkstra-by-cost-pruned-by-time/README.md) | Dijkstra by cost, pruned by time | `O(E · T · log(E · T))` | `O(E · T)` | [▶ animation](v2-dijkstra-by-cost-pruned-by-time/animation/index.html) |
