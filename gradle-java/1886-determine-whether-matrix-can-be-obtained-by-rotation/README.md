# 1886. Determine Whether Matrix Can Be Obtained By Rotation

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/)

## Problem

Return whether the binary matrix `mat` becomes equal to `target` by rotating it by 0, 90, 180 or 270 degrees.

**Example**
```
[[0,1],[1,0]], [[1,0],[0,1]] → true
[[0,1],[1,1]], [[1,0],[0,1]] → false
```

**Constraints**
* `1 <= n <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rotate-and-compare](v1-rotate-and-compare/README.md) | Rotate and compare | `O(n²)` | `O(n²)` | [▶ animation](v1-rotate-and-compare/animation/index.html) |
| [v2-four-comparisons-at-once](v2-four-comparisons-at-once/README.md) | Four comparisons at once | `O(n²)` | `O(1)` | [▶ animation](v2-four-comparisons-at-once/animation/index.html) |
