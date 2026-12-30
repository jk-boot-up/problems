# 1005. Maximize Sum Of Array After K Negations

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-sum-of-array-after-k-negations/)

## Problem

Choose an element and negate it, exactly `k` times (the same one may be chosen repeatedly). Return the largest possible sum.

**Example**
```
[4,2,3], k = 1       → 5
[3,-1,0,2], k = 3    → 6
[2,-3,-1,5,-4], k = 2 → 13
```

**Constraints**
* `1 <= nums.length <= 10^4`, `-100 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-flip](v1-sort-and-flip/README.md) | Sort and flip | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-flip/animation/index.html) |
| [v2-counting-sort-by-value](v2-counting-sort-by-value/README.md) | Counting sort by value | `O(n)` | `O(1)` | [▶ animation](v2-counting-sort-by-value/animation/index.html) |
