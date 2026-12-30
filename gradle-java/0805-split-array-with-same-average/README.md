# 805. Split Array With Same Average

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-array-with-same-average/)

## Problem

Split `nums` into two non-empty arrays with the same average. Return whether this is possible.

**Example**
```
[1,2,3,4,5,6,7,8] → true   ([1,4,5,8] and [2,3,6,7])
[3,1]             → false
```

**Constraints**
* `1 <= nums.length <= 30`, `0 <= nums[i] <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-meet-in-the-middle](v1-meet-in-the-middle/README.md) | Meet in the middle | `O(2^(n/2))` | `O(2^(n/2))` | [▶ animation](v1-meet-in-the-middle/animation/index.html) |
| [v2-subset-sums-with-their-sizes](v2-subset-sums-with-their-sizes/README.md) | Subset sums with their sizes | `O(n · total)` | `O(total)` | [▶ animation](v2-subset-sums-with-their-sizes/animation/index.html) |
