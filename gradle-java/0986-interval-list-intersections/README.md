# 986. Interval List Intersections

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/interval-list-intersections/)

## Problem

Two lists of closed intervals are each sorted and free of overlaps. Return the intersection of the two lists.

**Example**
```
A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]]
→ [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

**Constraints**
* up to `1000` intervals per list

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(m · n)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-two-pointers](v2-two-pointers/README.md) | Two pointers | `O(m + n)` | `O(1)` | [▶ animation](v2-two-pointers/animation/index.html) |
