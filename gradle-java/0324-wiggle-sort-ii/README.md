# 324. Wiggle Sort II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/wiggle-sort-ii/)

## Problem

Reorder `nums` in place so that `nums[0] < nums[1] > nums[2] < nums[3] …`. A solution always exists.

**Example**
```
[1,5,1,1,6,4] → [1,6,1,5,1,4]
[1,3,2,2,3,1] → [2,3,1,3,1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, `0 <= nums[i] <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-mix-two-halves](v1-sort-and-mix-two-halves/README.md) | Sort and mix two halves | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-mix-two-halves/animation/index.html) |
| [v2-fill-from-the-largest-with-counters](v2-fill-from-the-largest-with-counters/README.md) | Fill from the largest with counters | `O(n + V)` | `O(V)` | [▶ animation](v2-fill-from-the-largest-with-counters/animation/index.html) |
