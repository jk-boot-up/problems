# 566. Reshape the Matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reshape-the-matrix/)

## Problem

Reshape an `m × n` matrix into `r × c`, filling row by row in the original row-major order. If `r × c != m × n`, return the original matrix.

**Example**
```
mat = [[1,2],[3,4]], r = 1, c = 4 → [[1,2,3,4]]
mat = [[1,2],[3,4]], r = 2, c = 4 → [[1,2],[3,4]]
```

**Constraints**
* `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-put-everything-into-one-row](v1-put-everything-into-one-row/README.md) | Put everything into one row | `O(m · n)` | `O(m · n)` | [▶ animation](v1-put-everything-into-one-row/animation/index.html) |
| [v2-row-major-index-mapping](v2-row-major-index-mapping/README.md) | Row-major index mapping | `O(m·n)` | `O(m·n)` | [▶ animation](v2-row-major-index-mapping/animation/index.html) |
