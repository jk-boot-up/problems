# 2448. Minimum Cost to Make Array Equal

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-array-equal/)

## Problem

Raising or lowering `nums[i]` by 1 costs `cost[i]`. Return the smallest total cost that makes all elements equal.

**Example**
```
nums = [1,3,5,2], cost = [2,3,1,14] → 8   (all become 2)
nums = [2,2,2,2,2], cost = [4,2,8,1,3] → 0
```

**Constraints**
* `1 <= n <= 10^5`, values up to `10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-value-as-target](v1-try-every-value-as-target/README.md) | Try every value as target | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-value-as-target/animation/index.html) |
| [v2-binary-search-on-the-slope](v2-binary-search-on-the-slope/README.md) | Binary search on the slope | `O(n log V)` | `O(1)` | [▶ animation](v2-binary-search-on-the-slope/animation/index.html) |
| [v3-weighted-median](v3-weighted-median/README.md) | Weighted median | `O(n log n)` | `O(n)` | [▶ animation](v3-weighted-median/animation/index.html) |
