# 1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/)

## Problem

A cake of size `h × w` is cut completely at all given horizontal and vertical positions. Return the area of the largest piece modulo `10^9 + 7`.

**Example**
```
h = 5, w = 4, [1,2,4], [1,3] → 4
h = 5, w = 4, [3,1], [1]     → 6
```

**Constraints**
* `2 <= h, w <= 10^9`, up to `10^5` cuts per direction

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-every-piece](v1-look-at-every-piece/README.md) | Look at every piece | `O(n · m)` | `O(n + m)` | [▶ animation](v1-look-at-every-piece/animation/index.html) |
| [v2-largest-gap-in-each-direction](v2-largest-gap-in-each-direction/README.md) | Largest gap in each direction | `O(n log n + m log m)` | `O(n + m)` | [▶ animation](v2-largest-gap-in-each-direction/animation/index.html) |
