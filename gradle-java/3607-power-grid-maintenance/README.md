# 3607. Power Grid Maintenance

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-grid-for-each-check](v1-search-the-grid-for-each-check/README.md) | Search the grid for each check | `O(q · (c + n))` | `O(c + n)` | [▶ animation](v1-search-the-grid-for-each-check/animation/index.html) |
| [v2-grid-lists-with-moving-pointers](v2-grid-lists-with-moving-pointers/README.md) | Grid lists with moving pointers | `O((c + n) log c + q)` | `O(c)` | [▶ animation](v2-grid-lists-with-moving-pointers/animation/index.html) |
