# 2210. Count Hills and Valleys in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/)

## Problem

Equal neighbours form one group. A group is a hill if the closest different values on both sides are smaller, and a valley if both are larger. Groups at the border do not count. Return the number of hills and valleys.

**Example**
```
[2,4,1,1,6,5] → 3
[6,6,5,5,4,1] → 0
```

**Constraints**
* `3 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-both-neighbours](v1-search-both-neighbours/README.md) | Search both neighbours | `O(n²)` | `O(1)` | [▶ animation](v1-search-both-neighbours/animation/index.html) |
| [v2-remember-the-last-different-value](v2-remember-the-last-different-value/README.md) | Remember the last different value | `O(n)` | `O(1)` | [▶ animation](v2-remember-the-last-different-value/animation/index.html) |
