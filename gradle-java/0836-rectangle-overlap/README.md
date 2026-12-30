# 836. Rectangle Overlap

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rectangle-overlap/)

## Problem

A rectangle is `[x1, y1, x2, y2]` with the lower left and the upper right corner. Return whether the two rectangles share a positive area.

**Example**
```
[0,0,2,2], [1,1,3,3] → true
[0,0,1,1], [1,0,2,1] → false   (only an edge)
[0,0,1,1], [2,2,3,3] → false
```

**Constraints**
* coordinates from `-10^9` to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compute-the-common-rectangle](v1-compute-the-common-rectangle/README.md) | Compute the common rectangle | `O(1)` | `O(1)` | [▶ animation](v1-compute-the-common-rectangle/animation/index.html) |
| [v2-overlap-in-both-directions](v2-overlap-in-both-directions/README.md) | Overlap in both directions | `O(1)` | `O(1)` | [▶ animation](v2-overlap-in-both-directions/animation/index.html) |
