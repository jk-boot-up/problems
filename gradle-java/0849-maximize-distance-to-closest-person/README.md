# 849. Maximize Distance to Closest Person

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-distance-to-closest-person/)

## Problem

`seats[i]` is 1 if taken, 0 if empty. At least one seat is taken and one is empty. Choose an empty seat with the largest distance to the closest person and return that distance.

**Example**
```
[1,0,0,0,1,0,1] → 2
[1,0,0,0]       → 3
[0,1]           → 1
```

**Constraints**
* `2 <= seats.length <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-distance-from-both-sides](v1-distance-from-both-sides/README.md) | Distance from both sides | `O(n)` | `O(n)` | [▶ animation](v1-distance-from-both-sides/animation/index.html) |
| [v2-measure-the-gaps](v2-measure-the-gaps/README.md) | Measure the gaps | `O(n)` | `O(1)` | [▶ animation](v2-measure-the-gaps/animation/index.html) |
