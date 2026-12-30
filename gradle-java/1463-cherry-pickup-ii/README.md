# 1463. Cherry Pickup II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup-ii/)

## Problem

Two robots start in the upper left and upper right corner and go down one row per step, each to one of the three cells below. Each cell is collected once, also if both stand on it. Return the largest number of cherries.

**Example**
```
[[3,1,1],[2,5,1],[1,5,5],[2,1,1]] → 24
```

**Constraints**
* up to `70 × 70` cells with up to `100` cherries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-with-memory](v1-recursion-with-memory/README.md) | Recursion with memory | `O(rows · cols²)` | `O(rows · cols²)` | [▶ animation](v1-recursion-with-memory/animation/index.html) |
| [v2-row-by-row-for-both-robots](v2-row-by-row-for-both-robots/README.md) | Row by row for both robots | `O(rows · cols²)` | `O(cols²)` | [▶ animation](v2-row-by-row-for-both-robots/animation/index.html) |
