# 1353. Maximum Number of Events That Can Be Attended

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended/)

## Problem

`events[i] = [start, end]` can be attended on any single day from `start` to `end`. You can attend one event per day. Return the maximum number of events
you can attend.

**Example**
```
[[1,2],[2,3],[3,4]]       → 3
[[1,2],[2,3],[3,4],[1,2]] → 4
```

**Constraints**
* `1 <= events.length <= 10^5`, `1 <= start <= end <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-next-free-day-with-union-find](v1-next-free-day-with-union-find/README.md) | Next free day with union–find | `O(n log n + D)` | `O(D)` | [▶ animation](v1-next-free-day-with-union-find/animation/index.html) |
| [v2-day-by-day-with-a-min-heap](v2-day-by-day-with-a-min-heap/README.md) | Day by day with a min-heap | `O(n log n)` | `O(n)` | [▶ animation](v2-day-by-day-with-a-min-heap/animation/index.html) |
