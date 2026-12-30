# 54. Spiral Matrix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix/)

## Problem

Given an `m × n` matrix, return all of its elements in **spiral order** (clockwise, starting at the top-left).

**Example 1**
```
Input:  [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2**
```
Input:  [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

**Constraints**
* `1 <= m, n <= 10`, `-100 <= matrix[i][j] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-and-turn-at-obstacles](v1-walk-and-turn-at-obstacles/README.md) | Walk and turn at obstacles | `O(m · n)` | `O(m · n)` | [▶ animation](v1-walk-and-turn-at-obstacles/animation/index.html) |
| [v2-shrinking-boundaries](v2-shrinking-boundaries/README.md) | Shrinking boundaries | `O(m·n)` | `O(1)` | [▶ animation](v2-shrinking-boundaries/animation/index.html) |
