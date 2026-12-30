# 992. Subarrays with K Different Integers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarrays-with-k-different-integers/)

## Problem

Return the number of contiguous subarrays of `nums` that contain **exactly** `k` different integers.

**Example**
```
[1,2,1,2,3], k = 2 → 7
[1,2,1,3,4], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i], k <= nums.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-every-start](v1-extend-every-start/README.md) | Extend every start | `O(n²)` | `O(n)` | [▶ animation](v1-extend-every-start/animation/index.html) |
| [v2-at-most-k-minus-at-most-k-1](v2-at-most-k-minus-at-most-k-1/README.md) | At most k minus at most k − 1 | `O(n)` | `O(n)` | [▶ animation](v2-at-most-k-minus-at-most-k-1/animation/index.html) |
