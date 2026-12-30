# 1288. Remove Covered Intervals

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-covered-intervals/)

## Problem

Interval `[a,b)` is covered by `[c,d)` if `c <= a` and `b <= d`. Remove all covered intervals and return how many are left. All intervals are different.

**Example**
```
[[1,4],[3,6],[2,8]] → 2
[[1,4],[2,3]]       → 1
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-sort-then-one-pass](v2-sort-then-one-pass/README.md) | Sort, then one pass | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-then-one-pass/animation/index.html) |
