# 3488. Closest Equal Element Queries

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/closest-equal-element-queries/)

## Problem

`nums` is circular. For each query index `q`, return the smallest distance to another index with the same value, or `-1` if there is none.

**Example**
```
[1,3,1,4,1,3,2], queries [0,3,5] → [2,-1,3]
[1,2,3,4], queries [0,1,2,3]     → [-1,-1,-1,-1]
```

**Constraints**
* up to `10^5` numbers and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-outwards](v1-search-outwards/README.md) | Search outwards | `O(q · n)` | `O(1)` | [▶ animation](v1-search-outwards/animation/index.html) |
| [v2-two-rounds-in-each-direction](v2-two-rounds-in-each-direction/README.md) | Two rounds in each direction | `O(n + q)` | `O(n)` | [▶ animation](v2-two-rounds-in-each-direction/animation/index.html) |
