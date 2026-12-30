# 2615. Sum of Distances

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-distances/)

## Problem

For each index `i`, return the sum of `|i - j|` over all other indices `j` with `nums[j] == nums[i]`.

**Example**
```
[1,3,1,1,2] → [5,0,3,4,0]
[0,5,3]     → [0,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(n)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-running-count-and-sum-per-value](v2-running-count-and-sum-per-value/README.md) | Running count and sum per value | `O(n)` | `O(n)` | [▶ animation](v2-running-count-and-sum-per-value/animation/index.html) |
