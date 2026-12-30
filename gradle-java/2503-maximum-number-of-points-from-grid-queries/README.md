# 2503. Maximum Number of Points From Grid Queries

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-points-from-grid-queries/)

## Problem

For each query `q`, begin in the upper left cell. A cell can be entered only if its value is less than `q`; each new cell gives one point. Moves go in four directions. Return the largest number of points for each query.

**Example**
```
[[1,2,3],[2,5,7],[3,5,1]], [5,6,2] → [5,8,1]
[[5,2,1],[1,1,2]], [3]             → [0]
```

**Constraints**
* up to `10^5` cells and `10^4` queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-search-per-query](v1-one-search-per-query/README.md) | One search per query | `O(k · N)` | `O(N)` | [▶ animation](v1-one-search-per-query/animation/index.html) |
| [v2-answer-small-queries-first](v2-answer-small-queries-first/README.md) | Answer small queries first | `O(N log N + k log k)` | `O(N + k)` | [▶ animation](v2-answer-small-queries-first/animation/index.html) |
