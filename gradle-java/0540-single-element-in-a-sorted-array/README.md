# 540. Single Element in a Sorted Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/single-element-in-a-sorted-array/)

## Problem

In the sorted array `nums` every value appears exactly twice except one, which appears once. Find it in O(log n) time and O(1) space.

**Example**
```
[1,1,2,3,3,4,4,8,8]   → 2
[3,3,7,7,10,11,11]    → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-xor-everything](v1-xor-everything/README.md) | XOR everything | `O(n)` | `O(1)` | [▶ animation](v1-xor-everything/animation/index.html) |
| [v2-binary-search-on-pairs](v2-binary-search-on-pairs/README.md) | Binary search on pairs | `O(log n)` | `O(1)` | [▶ animation](v2-binary-search-on-pairs/animation/index.html) |
