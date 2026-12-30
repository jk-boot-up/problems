# 630. Course Schedule III

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/course-schedule-iii/)

## Problem

`courses[i] = [duration, lastDay]`: a course takes `duration` days without interruption and must be finished by `lastDay`. Only one at a time is possible, starting on day 1. Return the largest number of courses.

**Example**
```
[[100,200],[200,1300],[1000,1250],[2000,3200]] → 3
[[3,2],[4,3]]                                  → 0
```

**Constraints**
* `1 <= courses.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-shortest-time-per-number-of-courses](v1-shortest-time-per-number-of-courses/README.md) | Shortest time per number of courses | `O(n²)` | `O(n)` | [▶ animation](v1-shortest-time-per-number-of-courses/animation/index.html) |
| [v2-replace-the-longest-course](v2-replace-the-longest-course/README.md) | Replace the longest course | `O(n log n)` | `O(n)` | [▶ animation](v2-replace-the-longest-course/animation/index.html) |
