# 1027. Longest Arithmetic Subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-arithmetic-subsequence/)

## Problem

Return the length of the longest arithmetic subsequence of `nums`: the differences of neighbours are all the same; elements may be skipped.

**Example**
```
[3,6,9,12]          → 4
[9,4,7,2,10]        → 3   (4, 7, 10)
[20,1,15,3,10,5,8]  → 4   (20, 15, 10, 5)
```

**Constraints**
* `2 <= nums.length <= 1000`, `0 <= nums[i] <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-fix-the-first-two-elements](v1-fix-the-first-two-elements/README.md) | Fix the first two elements | `O(n³)` | `O(1)` | [▶ animation](v1-fix-the-first-two-elements/animation/index.html) |
| [v2-dp-by-last-index-and-difference](v2-dp-by-last-index-and-difference/README.md) | DP by last index and difference | `O(n²)` | `O(n · D)` | [▶ animation](v2-dp-by-last-index-and-difference/animation/index.html) |
