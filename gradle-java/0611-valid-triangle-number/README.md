# 611. Valid Triangle Number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-triangle-number/)

## Problem

Return the number of index triplets of `nums` whose values can be the sides of a triangle.

**Example**
```
[2,2,3,4] → 3
[4,2,3,4] → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-triplets](v1-test-all-triplets/README.md) | Test all triplets | `O(n³)` | `O(1)` | [▶ animation](v1-test-all-triplets/animation/index.html) |
| [v2-binary-search-for-the-third-side](v2-binary-search-for-the-third-side/README.md) | Binary search for the third side | `O(n² log n)` | `O(1)` | [▶ animation](v2-binary-search-for-the-third-side/animation/index.html) |
| [v3-fix-the-longest-side](v3-fix-the-longest-side/README.md) | Fix the longest side | `O(n²)` | `O(1)` | [▶ animation](v3-fix-the-longest-side/animation/index.html) |
