# 1751. Maximum Number of Events That Can Be Attended II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended-ii/)

## Problem

`events[i] = [start, end, value]`, with both days included. Attend at most `k` events, completely and without overlap (not even on a single day). Return the largest total value.

**Example**
```
[[1,2,4],[3,4,3],[2,3,1]], k = 2        → 7
[[1,2,4],[3,4,3],[2,3,10]], k = 2       → 10
[[1,1,1],[2,2,2],[3,3,3],[4,4,4]], k = 3 → 9
```

**Constraints**
* `k * events.length <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-or-skip-without-memory](v1-take-or-skip-without-memory/README.md) | Take or skip without memory | `O(2^n)` | `O(n)` | [▶ animation](v1-take-or-skip-without-memory/animation/index.html) |
| [v2-sort-by-end-day-binary-search](v2-sort-by-end-day-binary-search/README.md) | Sort by end day, binary search | `O(n log n + n · k)` | `O(n)` | [▶ animation](v2-sort-by-end-day-binary-search/animation/index.html) |
