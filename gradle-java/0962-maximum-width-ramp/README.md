# 962. Maximum Width Ramp

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-width-ramp/)

## Problem

A ramp is a pair `i < j` with `nums[i] <= nums[j]`; its width is `j - i`. Return the largest width, or 0.

**Example**
```
[6,0,8,2,1,5]         → 4   (0 at 1, 5 at 5)
[9,8,1,0,1,9,4,0,4,1] → 7
```

**Constraints**
* `2 <= nums.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-all-pairs](v1-check-all-pairs/README.md) | Check all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-check-all-pairs/animation/index.html) |
| [v2-sort-the-indices-by-value](v2-sort-the-indices-by-value/README.md) | Sort the indices by value | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-the-indices-by-value/animation/index.html) |
| [v3-stack-of-possible-starts](v3-stack-of-possible-starts/README.md) | Stack of possible starts | `O(n)` | `O(n)` | [▶ animation](v3-stack-of-possible-starts/animation/index.html) |
