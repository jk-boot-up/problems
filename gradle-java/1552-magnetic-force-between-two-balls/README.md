# 1552. Magnetic Force Between Two Balls

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/magnetic-force-between-two-balls/)

## Problem

Put `m` balls into baskets at different `position`s so that the smallest distance between any two balls is as large as possible. Return that distance.

**Example**
```
[1,2,3,4,7], m = 3              → 3
[5,4,3,2,1,1000000000], m = 2   → 999999999
```

**Constraints**
* `2 <= m <= position.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-distance-downwards](v1-try-every-distance-downwards/README.md) | Try every distance downwards | `O(n · R)` | `O(1)` | [▶ animation](v1-try-every-distance-downwards/animation/index.html) |
| [v2-binary-search-on-the-distance](v2-binary-search-on-the-distance/README.md) | Binary search on the distance | `O(n log n + n log R)` | `O(1)` | [▶ animation](v2-binary-search-on-the-distance/animation/index.html) |
