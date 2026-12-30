# 525. Contiguous Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/contiguous-array/)

## Problem

Given a binary array, return the length of the longest contiguous subarray with an equal number of 0s and 1s.

**Example**
```
[0,1]                 → 2
[0,1,0]               → 2
[0,1,1,1,1,1,0,0,0]   → 6
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-parts](v1-test-all-parts/README.md) | Test all parts | `O(n²)` | `O(1)` | [▶ animation](v1-test-all-parts/animation/index.html) |
| [v2-earliest-index-of-each-balance](v2-earliest-index-of-each-balance/README.md) | Earliest index of each balance | `O(n)` | `O(n)` | [▶ animation](v2-earliest-index-of-each-balance/animation/index.html) |
