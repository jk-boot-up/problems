# 2035. Partition Array Into Two Arrays to Minimize Sum Difference

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/)

## Problem

Divide the `2n` integers of `nums` into two arrays of length `n` so that the absolute difference of their sums is as small as possible. Return that difference.

**Example**
```
[3,9,7,3]        → 2
[-36,36]         → 72
[2,-1,0,4,-2,-9] → 0
```

**Constraints**
* `1 <= n <= 15`, `-10^7 <= nums[i] <= 10^7`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-choose-n-numbers-directly](v1-choose-n-numbers-directly/README.md) | Choose n numbers directly | `O(4^n)` | `O(n)` | [▶ animation](v1-choose-n-numbers-directly/animation/index.html) |
| [v2-meet-in-the-middle](v2-meet-in-the-middle/README.md) | Meet in the middle | `O(n · 2^n)` | `O(2^n)` | [▶ animation](v2-meet-in-the-middle/animation/index.html) |
