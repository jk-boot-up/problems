# 3532. Path Existence Queries in a Graph I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-existence-queries-in-a-graph-i/)

## Problem

Nodes `i` and `j` are connected if `|nums[i] - nums[j]| <= maxDiff`; `nums` is sorted. For each query `[u, v]`, return whether a path exists between `u` and `v`.

**Example**
```
nums = [1,3], maxDiff = 1, [[0,0],[0,1]]                     → [true,false]
nums = [2,5,6,8], maxDiff = 2, [[0,1],[0,2],[1,3],[2,3]]     → [false,false,true,true]
```

**Constraints**
* up to `10^5` nodes and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-union-find](v1-union-find/README.md) | Union-Find | `O((n + q) · α(n))` | `O(n)` | [▶ animation](v1-union-find/animation/index.html) |
| [v2-number-the-groups](v2-number-the-groups/README.md) | Number the groups | `O(n + q)` | `O(n)` | [▶ animation](v2-number-the-groups/animation/index.html) |
