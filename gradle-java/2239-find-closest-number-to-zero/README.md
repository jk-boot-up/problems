# 2239. Find Closest Number to Zero

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-closest-number-to-zero/)

## Problem

Return the number closest to 0; if two are equally close, return the larger one.

**Example**
```
[-4,-2,1,4,8] → 1
[2,-1,1]      → 1
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-by-distance](v1-sort-by-distance/README.md) | Sort by distance | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-by-distance/animation/index.html) |
| [v2-one-pass-with-two-criteria](v2-one-pass-with-two-criteria/README.md) | One pass with two criteria | `O(n)` | `O(1)` | [▶ animation](v2-one-pass-with-two-criteria/animation/index.html) |
