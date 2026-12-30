# 532. K-diff Pairs in an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-diff-pairs-in-an-array/)

## Problem

Return how many different pairs of values `(a, b)` with `|a - b| = k` can be formed from two different positions.

**Example**
```
[3,1,4,1,5], k = 2 → 2   ((1,3), (3,5))
[1,2,3,4,5], k = 1 → 4
[1,3,1,5,4], k = 0 → 1   ((1,1))
```

**Constraints**
* `1 <= nums.length <= 10^4`, `0 <= k <= 10^7`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-two-pointers](v1-sort-and-two-pointers/README.md) | Sort and two pointers | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-two-pointers/animation/index.html) |
| [v2-look-up-the-partner](v2-look-up-the-partner/README.md) | Look up the partner | `O(n)` | `O(n)` | [▶ animation](v2-look-up-the-partner/animation/index.html) |
