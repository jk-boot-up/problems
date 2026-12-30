# 1824. Minimum Sideway Jumps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-sideway-jumps/)

## Problem

A frog starts in lane 2 of a road with three lanes and moves from point 0 to `n`. `obstacles[i]` is the lane blocked at point `i` (0 for none). It moves forward if the lane is free at the next point, and can jump to any free lane at the same point. Return the fewest side jumps.

**Example**
```
[0,1,2,3,0]   → 2
[0,1,1,3,3,0] → 0
[0,2,1,0,3,0] → 2
```

**Constraints**
* `1 <= n <= 5 * 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-greedy-jump-only-when-blocked](v1-greedy-jump-only-when-blocked/README.md) | Greedy: jump only when blocked | `O(n)` | `O(1)` | [▶ animation](v1-greedy-jump-only-when-blocked/animation/index.html) |
| [v2-three-running-costs](v2-three-running-costs/README.md) | Three running costs | `O(n)` | `O(1)` | [▶ animation](v2-three-running-costs/animation/index.html) |
