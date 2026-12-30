# 3108. Minimum Cost Walk in Weighted Graph

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-walk-in-weighted-graph/)

## Problem

The cost of a walk is the bitwise AND of all its edge weights; edges and nodes may be repeated. For each query `[s, t]`, return the lowest cost of a walk from `s` to `t`, or -1 if none exists.

**Example**
```
n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]] → [1,-1]
n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]] → [0]
```

**Constraints**
* up to `10^5` nodes, edges and queries; `s != t`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-each-component](v1-search-each-component/README.md) | Search each component | `O(n + e + q)` | `O(n + e)` | [▶ animation](v1-search-each-component/animation/index.html) |
| [v2-union-with-the-and-of-all-weights](v2-union-with-the-and-of-all-weights/README.md) | Union with the AND of all weights | `O(n + e + q)` | `O(n)` | [▶ animation](v2-union-with-the-and-of-all-weights/animation/index.html) |
