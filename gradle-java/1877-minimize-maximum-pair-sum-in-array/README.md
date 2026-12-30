# 1877. Minimize Maximum Pair Sum in Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/)

## Problem

Divide the elements of `nums` (even length) into pairs so that the largest pair sum is as small as possible, and return it.

**Example**
```
[3,5,2,3]     → 7   ((3, 3), (5, 2))
[3,5,4,2,4,6] → 8
```

**Constraints**
* `2 <= n <= 10^5`, values up to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-counting-sort](v1-counting-sort/README.md) | Counting sort | `O(n + V)` | `O(V)` | [▶ animation](v1-counting-sort/animation/index.html) |
| [v2-smallest-with-largest](v2-smallest-with-largest/README.md) | Smallest with largest | `O(n log n)` | `O(1)` | [▶ animation](v2-smallest-with-largest/animation/index.html) |
