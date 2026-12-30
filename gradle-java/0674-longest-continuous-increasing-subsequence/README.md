# 674. Longest Continuous Increasing Subsequence

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-continuous-increasing-subsequence/)

## Problem

Return the length of the longest strictly increasing **contiguous** subarray.

**Example**
```
[1,3,5,4,7] → 3,   [2,2,2,2,2] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-running-length](v2-running-length/README.md) | Running length | `O(n)` | `O(1)` | [▶ animation](v2-running-length/animation/index.html) |
