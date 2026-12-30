# 75. Sort Colors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-colors/)

## Problem

`nums` holds only `0`, `1` and `2` (red, white, blue). Sort it **in place** so equal colours are adjacent in that order, without a
library sort.

**Example**
```
[2,0,2,1,1,0] → [0,0,1,1,2,2]
```

**Constraints**
* `1 <= n <= 300`

**Follow-up:** one pass, constant space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-colors](v1-count-the-colors/README.md) | Count the colors | `O(n)` | `O(1)` | [▶ animation](v1-count-the-colors/animation/index.html) |
| [v2-dutch-national-flag](v2-dutch-national-flag/README.md) | Dutch national flag | `O(n)` | `O(1)` | [▶ animation](v2-dutch-national-flag/animation/index.html) |
