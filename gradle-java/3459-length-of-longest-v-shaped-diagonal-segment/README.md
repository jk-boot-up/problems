# 3459. Length of Longest V-Shaped Diagonal Segment

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-v-shaped-diagonal-segment/)

## Problem

A segment starts at a cell with 1 and continues diagonally with `2, 0, 2, 0, …`. It may turn once by 90 degrees clockwise to another diagonal direction. Return the length of the longest one, or 0.

**Example**
```
[[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]] → 5
[[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],[0,0,2,2,2],[2,0,0,2,0]] → 5
[[1]]                                                         → 1
```

**Constraints**
* `1 <= n, m <= 500`, values 0, 1 and 2

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-turning-point](v1-try-every-turning-point/README.md) | Try every turning point | `O(n · m · L²)` | `O(1)` | [▶ animation](v1-try-every-turning-point/animation/index.html) |
| [v2-memoize-position-direction-and-turn](v2-memoize-position-direction-and-turn/README.md) | Memoize position, direction and turn | `O(n · m)` | `O(n · m)` | [▶ animation](v2-memoize-position-direction-and-turn/animation/index.html) |
