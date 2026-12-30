# 2176. Count Equal and Divisible Pairs in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-equal-and-divisible-pairs-in-an-array/)

## Problem

Count the pairs `i < j` with `nums[i] == nums[j]` for which `i · j` is divisible by `k`.

**Example**
```
[3,1,2,2,2,1,3], k = 2 → 4
[1,2,3,4], k = 1       → 0
```

**Constraints**
* `1 <= nums.length <= 100`, values and `k` up to `100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-group-by-common-divisor-with-k](v2-group-by-common-divisor-with-k/README.md) | Group by common divisor with k | `O(n · k)` | `O(v · k)` | [▶ animation](v2-group-by-common-divisor-with-k/animation/index.html) |
