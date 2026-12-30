# 947. Most Stones Removed with Same Row or Column

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/)

## Problem

A stone can be removed if another remaining stone is in the same row or column. Return the largest number of stones that can be removed.

**Example**
```
[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]] → 5
[[0,0],[0,2],[1,1],[2,0],[2,2]]       → 3
[[0,0]]                               → 0
```

**Constraints**
* `1 <= stones.length <= 1000`, coordinates up to `10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dfs-over-stones](v1-dfs-over-stones/README.md) | DFS over stones | `O(n²)` | `O(n)` | [▶ animation](v1-dfs-over-stones/animation/index.html) |
| [v2-union-rows-and-columns](v2-union-rows-and-columns/README.md) | Union rows and columns | `O(n · α(n))` | `O(n)` | [▶ animation](v2-union-rows-and-columns/animation/index.html) |
