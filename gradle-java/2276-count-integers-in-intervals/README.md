# 2276. Count Integers in Intervals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-integers-in-intervals/)

## Problem

`add(left, right)` adds the interval `[left, right]` to a set of intervals. `count()` returns how many whole numbers lie in at least one interval.

**Example**
```
add(2,3), add(7,10), count() → 6
add(5,8), count() → 8
```

**Constraints**
* numbers up to `10^9`, up to `10^5` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-list-of-intervals](v1-list-of-intervals/README.md) | List of intervals | `O(n)` | `O(n)` | [▶ animation](v1-list-of-intervals/animation/index.html) |
| [v2-sorted-map-of-separate-intervals](v2-sorted-map-of-separate-intervals/README.md) | Sorted map of separate intervals | `O(log n)` | `O(n)` | [▶ animation](v2-sorted-map-of-separate-intervals/animation/index.html) |
