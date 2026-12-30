# 3471. Find the Largest Almost Missing Integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-largest-almost-missing-integer/)

## Problem

A number is almost missing if it occurs in exactly one subarray of length `k`. Return the largest almost missing number, or `-1`.

**Example**
```
[3,9,2,1,7], k = 3   → 7
[3,9,7,2,1,7], k = 4 → 3
[0,0], k = 1         → -1
```

**Constraints**
* `1 <= k <= n <= 50`, values from `0` to `50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-every-window](v1-look-at-every-window/README.md) | Look at every window | `O(n · k)` | `O(1)` | [▶ animation](v1-look-at-every-window/animation/index.html) |
| [v2-only-the-ends-matter](v2-only-the-ends-matter/README.md) | Only the ends matter | `O(n)` | `O(1)` | [▶ animation](v2-only-the-ends-matter/animation/index.html) |
