# 1537. Get the Maximum Score

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/get-the-maximum-score/)

## Problem

`nums1` and `nums2` are strictly increasing. A path runs through one of them from left to right and may switch to the other array at a value that occurs in both. Return the largest sum of the visited values (common values count once), modulo `10^9 + 7`.

**Example**
```
[2,4,5,8,10], [4,6,8,9]      → 30   (2, 4, 6, 8, 10)
[1,3,5,7,9], [3,5,100]       → 109
[1,2,3,4,5], [6,7,8,9,10]    → 40
```

**Constraints**
* up to `10^5` values each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-from-each-position](v1-recursion-from-each-position/README.md) | Recursion from each position | `O(m + n)` | `O(m + n)` | [▶ animation](v1-recursion-from-each-position/animation/index.html) |
| [v2-best-of-the-parts-between-common-values](v2-best-of-the-parts-between-common-values/README.md) | Best of the parts between common values | `O(m + n)` | `O(1)` | [▶ animation](v2-best-of-the-parts-between-common-values/animation/index.html) |
