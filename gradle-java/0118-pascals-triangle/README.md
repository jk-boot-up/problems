# 118. Pascal's Triangle

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pascals-triangle/)

## Problem

Return the first `numRows` rows of Pascal's triangle.

**Example**
```
numRows = 5 → [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**Constraints**
* `1 <= numRows <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-row-by-row](v1-row-by-row/README.md) | Row by row | `O(n²)` | `O(1)` | [▶ animation](v1-row-by-row/animation/index.html) |
| [v2-direct-formula](v2-direct-formula/README.md) | Direct formula | `O(n²)` | `O(1)` | [▶ animation](v2-direct-formula/animation/index.html) |
