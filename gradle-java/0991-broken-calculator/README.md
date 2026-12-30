# 991. Broken Calculator

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/broken-calculator/)

## Problem

A calculator shows `startValue`. It can only double the number or subtract 1. Return the fewest operations to reach `target`.

**Example**
```
2 → 3 : 2   (2, 4, 3)
5 → 8 : 2   (5, 4, 8)
3 → 10: 3   (3, 6, 5, 10)
```

**Constraints**
* `1 <= startValue, target <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-breadth-first-search](v1-breadth-first-search/README.md) | Breadth-first search | `O(target + startValue)` | `O(target + startValue)` | [▶ animation](v1-breadth-first-search/animation/index.html) |
| [v2-work-backwards-from-the-target](v2-work-backwards-from-the-target/README.md) | Work backwards from the target | `O(log target)` | `O(1)` | [▶ animation](v2-work-backwards-from-the-target/animation/index.html) |
