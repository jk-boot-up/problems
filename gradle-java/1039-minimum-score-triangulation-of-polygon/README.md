# 1039. Minimum Score Triangulation of Polygon

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/)

## Problem

A convex polygon has a value at each corner. Divide it into triangles; each one costs the product of its three corner values. Return the lowest total cost.

**Example**
```
[1,2,3]       → 6
[3,7,4,5]     → 144
[1,3,1,4,1,5] → 13
```

**Constraints**
* `3 <= n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-recursion](v1-plain-recursion/README.md) | Plain recursion | `O(3^n)` | `O(n)` | [▶ animation](v1-plain-recursion/animation/index.html) |
| [v2-the-triangle-on-each-edge](v2-the-triangle-on-each-edge/README.md) | The triangle on each edge | `O(n³)` | `O(n²)` | [▶ animation](v2-the-triangle-on-each-edge/animation/index.html) |
