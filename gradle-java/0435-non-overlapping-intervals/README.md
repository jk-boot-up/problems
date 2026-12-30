# 435. Non-overlapping Intervals

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/non-overlapping-intervals/)

## Problem

Return the minimum number of intervals to remove so the rest do not overlap (touching at an endpoint is fine).

**Example**
```
[[1,2],[2,3],[3,4],[1,3]] → 1
[[1,2],[1,2],[1,2]]       → 2
[[1,2],[2,3]]             → 0
```

**Constraints**
* `1 <= intervals.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-longest-chain-of-intervals](v1-longest-chain-of-intervals/README.md) | Longest chain of intervals | `O(n²)` | `O(n)` | [▶ animation](v1-longest-chain-of-intervals/animation/index.html) |
| [v2-greedy-by-end](v2-greedy-by-end/README.md) | Greedy by end | `O(n log n)` | `O(log n)` | [▶ animation](v2-greedy-by-end/animation/index.html) |
