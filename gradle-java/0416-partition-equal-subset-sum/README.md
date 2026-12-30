# 416. Partition Equal Subset Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-equal-subset-sum/)

## Problem

Return `true` if `nums` can be split into two subsets with equal sums.

**Example**
```
[1,5,11,5] → true ([1,5,5] and [11]),   [1,2,3,5] → false
```

**Constraints**
* `1 <= nums.length <= 200`; `1 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-or-leave](v1-take-or-leave/README.md) | Take or leave | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-take-or-leave/animation/index.html) |
| [v2-0-1-knapsack-on-sums](v2-0-1-knapsack-on-sums/README.md) | 0/1 knapsack on sums | `O(n · S)` | `O(S)` | [▶ animation](v2-0-1-knapsack-on-sums/animation/index.html) |
