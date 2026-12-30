# 498. Diagonal Traverse

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/diagonal-traverse/)

## Problem

Return all elements of an `m x n` matrix in diagonal order: start at the top-left, go up-right along the first diagonal, down-left along the next, and so on.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,2,4,7,5,3,6,8,9]
[[1,2],[3,4]]             → [1,2,3,4]
```

**Constraints**
* `1 <= m * n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-group-cells-by-r-c](v1-group-cells-by-r-c/README.md) | Group cells by r + c | `O(m · n)` | `O(m · n)` | [▶ animation](v1-group-cells-by-r-c/animation/index.html) |
| [v2-walk-diagonal-by-diagonal](v2-walk-diagonal-by-diagonal/README.md) | Walk diagonal by diagonal | `O(m · n)` | `O(1)` | [▶ animation](v2-walk-diagonal-by-diagonal/animation/index.html) |
