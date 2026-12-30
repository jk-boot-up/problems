# 57. Insert Interval

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insert-interval/)

## Problem

`intervals` is sorted by start and non-overlapping. Insert `newInterval` and merge where needed, so the result is still
sorted and non-overlapping. Return the result.

**Example 1**
```
Input:  intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
```

**Example 2**
```
Input:  intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
```

**Constraints**
* `0 <= intervals.length <= 10^4`; `0 <= start <= end <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-append-sort-and-merge](v1-append-sort-and-merge/README.md) | Append, sort and merge | `O(n log n)` | `O(n)` | [▶ animation](v1-append-sort-and-merge/animation/index.html) |
| [v2-three-phase-linear-scan](v2-three-phase-linear-scan/README.md) | Three-phase linear scan | `O(n)` | `O(n)` | [▶ animation](v2-three-phase-linear-scan/animation/index.html) |
