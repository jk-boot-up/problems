# 945. Minimum Increment to Make Array Unique

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-increment-to-make-array-unique/)

## Problem

One move increases a number by 1. Return the smallest number of moves until all numbers are different.

**Example**
```
[1,2,2]       → 1
[3,2,1,2,1,7] → 6
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-raise](v1-sort-and-raise/README.md) | Sort and raise | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-raise/animation/index.html) |
| [v2-push-the-surplus-upwards](v2-push-the-surplus-upwards/README.md) | Push the surplus upwards | `O(n + V)` | `O(V)` | [▶ animation](v2-push-the-surplus-upwards/animation/index.html) |
