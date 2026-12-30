# 832. Flipping an Image

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/flipping-an-image/)

## Problem

Reverse each row of the binary matrix, then replace every 0 by 1 and every 1 by 0. Return the result.

**Example**
```
[[1,1,0],[1,0,1],[0,0,0]] → [[1,0,0],[0,1,0],[1,1,1]]
```

**Constraints**
* `1 <= n <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-new-matrix](v1-new-matrix/README.md) | New matrix | `O(n²)` | `O(n²)` | [▶ animation](v1-new-matrix/animation/index.html) |
| [v2-swap-and-invert-together](v2-swap-and-invert-together/README.md) | Swap and invert together | `O(n²)` | `O(1)` | [▶ animation](v2-swap-and-invert-together/animation/index.html) |
