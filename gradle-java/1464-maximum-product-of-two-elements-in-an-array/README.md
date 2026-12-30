# 1464. Maximum Product of Two Elements in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/)

## Problem

Choose two different indices `i` and `j` and return the largest value of `(nums[i] - 1) * (nums[j] - 1)`.

**Example**
```
[3,4,5,2] → 12
[1,5,4,5] → 16
[3,7]     → 12
```

**Constraints**
* `2 <= nums.length <= 500`, `1 <= nums[i] <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-pairs](v1-all-pairs/README.md) | All pairs | `O(n²)` | `O(1)` | [▶ animation](v1-all-pairs/animation/index.html) |
| [v2-sort](v2-sort/README.md) | Sort | `O(n log n)` | `O(1)` | [▶ animation](v2-sort/animation/index.html) |
| [v3-track-the-two-largest](v3-track-the-two-largest/README.md) | Track the two largest | `O(n)` | `O(1)` | [▶ animation](v3-track-the-two-largest/animation/index.html) |
