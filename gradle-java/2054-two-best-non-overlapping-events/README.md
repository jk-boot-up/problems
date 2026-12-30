# 2054. Two Best Non-Overlapping Events

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-best-non-overlapping-events/)

## Problem

`events[i] = [start, end, value]`, both ends included. Choose at most two events that do not overlap (the second starts after the first has ended) and return the largest sum of values.

**Example**
```
[[1,3,2],[4,5,2],[2,4,3]] → 4
[[1,3,2],[4,5,2],[1,5,5]] → 5
[[1,5,3],[1,5,1],[6,6,5]] → 8
```

**Constraints**
* `2 <= events.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-pairs](v1-all-pairs/README.md) | All pairs | `O(n²)` | `O(1)` | [▶ animation](v1-all-pairs/animation/index.html) |
| [v2-best-finished-event](v2-best-finished-event/README.md) | Best finished event | `O(n log n)` | `O(n)` | [▶ animation](v2-best-finished-event/animation/index.html) |
