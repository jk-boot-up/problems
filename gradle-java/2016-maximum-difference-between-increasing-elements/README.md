# 2016. Maximum Difference Between Increasing Elements

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-difference-between-increasing-elements/)

## Problem

Return the largest `nums[j] - nums[i]` with `i < j` and `nums[i] < nums[j]`, or -1.

**Example**
```
[7,1,5,4]  → 4
[9,4,3,2]  → -1
[1,5,2,10] → 9
```

**Constraints**
* `2 <= nums.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-remember-the-smallest-so-far](v2-remember-the-smallest-so-far/README.md) | Remember the smallest so far | `O(n)` | `O(1)` | [▶ animation](v2-remember-the-smallest-so-far/animation/index.html) |
