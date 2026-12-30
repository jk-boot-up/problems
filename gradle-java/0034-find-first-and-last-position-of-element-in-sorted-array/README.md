# 34. Find First and Last Position of Element in Sorted Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

## Problem

Given a sorted array `nums`, return the first and last index of `target` as `[first, last]`, or `[-1, -1]` if it is absent. Run in
O(log n).

**Example**
```
nums = [5,7,7,8,8,10]:  target 8 → [3,4],  target 6 → [-1,-1]
```

**Constraints**
* `0 <= nums.length <= 10^5`; sorted non-decreasing.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-pass](v1-one-pass/README.md) | One pass | `O(n)` | `O(1)` | [▶ animation](v1-one-pass/animation/index.html) |
| [v2-two-lower-bounds](v2-two-lower-bounds/README.md) | Two lower bounds | `O(log n)` | `O(1)` | [▶ animation](v2-two-lower-bounds/animation/index.html) |
