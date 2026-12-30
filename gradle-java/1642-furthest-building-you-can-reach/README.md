# 1642. Furthest Building You Can Reach

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/furthest-building-you-can-reach/)

## Problem

Going from building `i` to a taller building `i + 1` takes either one ladder or as many bricks as the height difference. Going down or level is free. Return the furthest building index you can reach from building 0.

**Example**
```
heights = [4,2,7,6,9,14,12], bricks = 5, ladders = 1              → 4
heights = [4,12,2,7,3,18,20,3,19], bricks = 10, ladders = 2       → 7
heights = [14,3,19,3], bricks = 17, ladders = 0                   → 3
```

**Constraints**
* `1 <= heights.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-on-the-distance](v1-binary-search-on-the-distance/README.md) | Binary search on the distance | `O(n log² n)` | `O(n)` | [▶ animation](v1-binary-search-on-the-distance/animation/index.html) |
| [v2-ladders-for-the-largest-climbs](v2-ladders-for-the-largest-climbs/README.md) | Ladders for the largest climbs | `O(n log L)` | `O(L)` | [▶ animation](v2-ladders-for-the-largest-climbs/animation/index.html) |
