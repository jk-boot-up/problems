# 2812. Find the Safest Path in a Grid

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-lower-the-limit-step-by-step](v1-lower-the-limit-step-by-step/README.md) | Lower the limit step by step | `O(n³)` | `O(n²)` | [▶ animation](v1-lower-the-limit-step-by-step/animation/index.html) |
| [v2-distance-map-and-widest-path](v2-distance-map-and-widest-path/README.md) | Distance map and widest path | `O(n² log n)` | `O(n²)` | [▶ animation](v2-distance-map-and-widest-path/animation/index.html) |
