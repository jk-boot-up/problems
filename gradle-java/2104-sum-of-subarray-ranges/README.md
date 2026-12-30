# 2104. Sum of Subarray Ranges

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-subarray-ranges/)

## Problem

The range of a subarray is its largest minus its smallest element. Return the sum of the ranges of all subarrays.

**Example**
```
[1,2,3]        → 4
[1,3,3]        → 4
[4,-2,-3,4,1]  → 59
```

**Constraints**
* `1 <= nums.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-every-subarray](v1-extend-every-subarray/README.md) | Extend every subarray | `O(n²)` | `O(1)` | [▶ animation](v1-extend-every-subarray/animation/index.html) |
| [v2-contribution-as-maximum-and-minimum](v2-contribution-as-maximum-and-minimum/README.md) | Contribution as maximum and minimum | `O(n)` | `O(n)` | [▶ animation](v2-contribution-as-maximum-and-minimum/animation/index.html) |
