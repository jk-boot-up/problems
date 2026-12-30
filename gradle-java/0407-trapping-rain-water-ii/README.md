# 407. Trapping Rain Water II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/trapping-rain-water-ii/)

## Problem

`heightMap[r][c]` is the height of a cell in a grid. Return how much water it can hold after rain.

**Example**
```
[[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]                        → 4
[[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]      → 10
```

**Constraints**
* `1 <= m, n <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-lower-the-level-until-stable](v1-lower-the-level-until-stable/README.md) | Lower the level until stable | `O((m · n)²)` | `O(m · n)` | [▶ animation](v1-lower-the-level-until-stable/animation/index.html) |
| [v2-flood-from-the-lowest-border](v2-flood-from-the-lowest-border/README.md) | Flood from the lowest border | `O(m · n · log(m · n))` | `O(m · n)` | [▶ animation](v2-flood-from-the-lowest-border/animation/index.html) |
