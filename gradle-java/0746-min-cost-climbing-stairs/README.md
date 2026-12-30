# 746. Min Cost Climbing Stairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/)

## Problem

`cost[i]` is the price of stepping off stair `i`; from there you climb 1 or 2 stairs. You may start at stair 0 or 1. Return the minimum cost
to reach the top (just past the last stair).

**Example**
```
[10,15,20] → 15,   [1,100,1,1,1,100,1,1,100,1] → 6
```

**Constraints**
* `2 <= cost.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-table](v2-table/README.md) | Table | `O(n)` | `O(n)` | [▶ animation](v2-table/animation/index.html) |
| [v3-two-rolling-values](v3-two-rolling-values/README.md) | Two rolling values | `O(n)` | `O(1)` | [▶ animation](v3-two-rolling-values/animation/index.html) |
