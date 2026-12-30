# 1277. Count Square Submatrices with All Ones

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-square-submatrices-with-all-ones/)

## Problem

Return how many square submatrices of a binary matrix contain only ones.

**Example**
```
[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15
[[1,0,1],[1,1,0],[1,1,0]]       → 7
```

**Constraints**
* `1 <= m, n <= 300`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-grow-a-square-from-each-corner](v1-grow-a-square-from-each-corner/README.md) | Grow a square from each corner | `O(m · n · min(m, n)²)` | `O(1)` | [▶ animation](v1-grow-a-square-from-each-corner/animation/index.html) |
| [v2-dp-on-the-bottom-right-corner](v2-dp-on-the-bottom-right-corner/README.md) | DP on the bottom-right corner | `O(m · n)` | `O(n)` | [▶ animation](v2-dp-on-the-bottom-right-corner/animation/index.html) |
