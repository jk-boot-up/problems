# 3507. Minimum Pair Removal to Sort Array I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-pair-removal-to-sort-array-i/)

## Problem

One operation takes the neighbouring pair with the smallest sum (the leftmost one on a tie) and replaces it by its sum. Return the number of operations until the array is non-decreasing.

**Example**
```
[5,2,3,1] → 2   ([5,2,4], then [5,6])
[1,2,2]   → 0
```

**Constraints**
* `1 <= n <= 50`, numbers from `-1000` to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-and-shift](v1-search-and-shift/README.md) | Search and shift | `O(n²)` | `O(n)` | [▶ animation](v1-search-and-shift/animation/index.html) |
| [v2-heap-and-linked-neighbours](v2-heap-and-linked-neighbours/README.md) | Heap and linked neighbours | `O(n log n)` | `O(n)` | [▶ animation](v2-heap-and-linked-neighbours/animation/index.html) |
