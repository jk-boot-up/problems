# 973. K Closest Points to Origin

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/)

## Problem

Return the `k` points closest to the origin `(0, 0)` by Euclidean distance, in any order.

**Example**
```
points = [[1,3],[-2,2]], k = 1          → [[-2,2]]
points = [[3,3],[5,-1],[-2,4]], k = 2   → [[3,3],[-2,4]]
```

**Constraints**
* `1 <= k <= points.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-all-points](v1-sort-all-points/README.md) | Sort all points | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-all-points/animation/index.html) |
| [v2-max-heap-of-size-k](v2-max-heap-of-size-k/README.md) | Max-heap of size k | `O(n log k)` | `O(k)` | [▶ animation](v2-max-heap-of-size-k/animation/index.html) |
| [v3-quickselect](v3-quickselect/README.md) | Quickselect | `O(n)` | `O(1)` | [▶ animation](v3-quickselect/animation/index.html) |
