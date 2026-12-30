# 658. Find K Closest Elements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-k-closest-elements/)

## Problem

Given a sorted array, return the `k` elements closest to `x`, in ascending order. `a` is closer than `b` if `|a - x| < |b - x|`, or equal
distance and `a < b`.

**Example**
```
arr = [1,2,3,4,5], k = 4, x = 3  → [1,2,3,4]
arr = [1,1,2,3,4,5], k = 4, x = -1 → [1,1,2,3]
```

**Constraints**
* `1 <= k <= arr.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-by-distance](v1-sort-by-distance/README.md) | Sort by distance | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-by-distance/animation/index.html) |
| [v2-shrink-from-both-ends](v2-shrink-from-both-ends/README.md) | Shrink from both ends | `O(n)` | `O(1)` | [▶ animation](v2-shrink-from-both-ends/animation/index.html) |
| [v3-binary-search-on-the-window-start](v3-binary-search-on-the-window-start/README.md) | Binary search on the window start | `O(log(n − k) + k)` | `O(1)` | [▶ animation](v3-binary-search-on-the-window-start/animation/index.html) |
