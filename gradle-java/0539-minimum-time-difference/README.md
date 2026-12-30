# 539. Minimum Time Difference

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-difference/)

## Problem

Return the smallest difference in minutes between any two of the times `"HH:MM"`. The clock wraps around at midnight.

**Example**
```
["23:59","00:00"]         → 1
["00:00","23:59","00:00"] → 0
```

**Constraints**
* `2 <= timePoints.length <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-times](v1-sort-the-times/README.md) | Sort the times | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-times/animation/index.html) |
| [v2-mark-the-minutes-of-the-day](v2-mark-the-minutes-of-the-day/README.md) | Mark the minutes of the day | `O(n)` | `O(1)` | [▶ animation](v2-mark-the-minutes-of-the-day/animation/index.html) |
