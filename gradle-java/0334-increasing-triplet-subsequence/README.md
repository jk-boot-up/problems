# 334. Increasing Triplet Subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/increasing-triplet-subsequence/)

## Problem

Return `true` if there are indices `i < j < k` with `nums[i] < nums[j] < nums[k]`.

**Example**
```
[1,2,3,4,5] → true,   [5,4,3,2,1] → false,   [2,1,5,0,4,6] → true
```

**Constraints**
* `1 <= nums.length <= 5 * 10^5`

**Follow-up:** O(n) time, O(1) space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-smaller-before-and-larger-behind](v1-smaller-before-and-larger-behind/README.md) | Smaller before and larger behind | `O(n)` | `O(n)` | [▶ animation](v1-smaller-before-and-larger-behind/animation/index.html) |
| [v2-two-smallest-tails](v2-two-smallest-tails/README.md) | Two smallest tails | `O(n)` | `O(1)` | [▶ animation](v2-two-smallest-tails/animation/index.html) |
