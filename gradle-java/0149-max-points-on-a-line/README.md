# 149. Max Points on a Line

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-points-on-a-line/)

## Problem

Given an array of distinct `points[i] = [x, y]`, return the maximum number of points that lie on the same straight line.

**Example**
```
[[1,1],[2,2],[3,3]] → 3
[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] → 4
```

**Constraints**
* `1 <= points.length <= 300`; `-10^4 <= x, y <= 10^4`; all points are distinct.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-line](v1-test-every-line/README.md) | Test every line | `O(n³)` | `O(1)` | [▶ animation](v1-test-every-line/animation/index.html) |
| [v2-slope-counting-per-anchor](v2-slope-counting-per-anchor/README.md) | Slope counting per anchor | `O(n² log C)` | `O(n)` | [▶ animation](v2-slope-counting-per-anchor/animation/index.html) |
