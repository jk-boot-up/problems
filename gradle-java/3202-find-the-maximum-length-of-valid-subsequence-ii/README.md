# 3202. Find the Maximum Length of Valid Subsequence II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/)

## Problem

A subsequence is valid if the sums of all pairs of neighbours have the same remainder when divided by `k`. Return the length of the longest one.

**Example**
```
[1,2,3,4,5], k = 2   → 5
[1,4,2,3,1,4], k = 3 → 4   ([1,4,1,4])
```

**Constraints**
* `2 <= nums.length <= 1000`, `1 <= k <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-of-the-last-two-remainders](v1-table-of-the-last-two-remainders/README.md) | Table of the last two remainders | `O(n · k)` | `O(k²)` | [▶ animation](v1-table-of-the-last-two-remainders/animation/index.html) |
| [v2-fix-the-common-remainder](v2-fix-the-common-remainder/README.md) | Fix the common remainder | `O(n · k)` | `O(k)` | [▶ animation](v2-fix-the-common-remainder/animation/index.html) |
