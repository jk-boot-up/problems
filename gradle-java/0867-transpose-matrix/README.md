# 867. Transpose Matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/transpose-matrix/)

## Problem

Return the transpose of `matrix`: rows become columns.

**Example**
```
[[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
```

**Constraints**
* `1 <= m * n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-block-by-block](v1-block-by-block/README.md) | Block by block | `O(m · n)` | `O(1)` | [▶ animation](v1-block-by-block/animation/index.html) |
| [v2-swap-row-and-column](v2-swap-row-and-column/README.md) | Swap row and column | `O(m · n)` | `O(1)` | [▶ animation](v2-swap-row-and-column/animation/index.html) |
