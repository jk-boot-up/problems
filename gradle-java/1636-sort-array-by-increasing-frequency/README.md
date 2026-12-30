# 1636. Sort Array by Increasing Frequency

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-array-by-increasing-frequency/)

## Problem

Sort `nums` by increasing frequency of the values. Values with the same frequency are in decreasing order.

**Example**
```
[1,1,2,2,2,3]          → [3,1,1,2,2,2]
[2,3,1,3,2]            → [1,3,3,2,2]
[-1,1,-6,4,5,-6,1,4,1] → [5,-1,4,4,-6,-6,1,1,1]
```

**Constraints**
* `1 <= nums.length <= 100`, `-100 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-repeatedly-pick-the-rarest](v1-repeatedly-pick-the-rarest/README.md) | Repeatedly pick the rarest | `O(U²) + O(n)` | `O(U)` | [▶ animation](v1-repeatedly-pick-the-rarest/animation/index.html) |
| [v2-sort-by-count-then-value](v2-sort-by-count-then-value/README.md) | Sort by count, then value | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-by-count-then-value/animation/index.html) |
