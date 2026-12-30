# 1186. Maximum Subarray Sum with One Deletion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Kadane's Algorithm &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/)

## Problem

Return the largest sum of a non-empty subarray from which at most one element may be deleted; at least one element must remain.

**Example**
```
[1,-2,0,3]    → 4   (delete -2)
[1,-2,-2,3]   → 3
[-1,-1,-1,-1] → -1
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-best-sums-on-both-sides](v1-best-sums-on-both-sides/README.md) | Best sums on both sides | `O(n)` | `O(n)` | [▶ animation](v1-best-sums-on-both-sides/animation/index.html) |
| [v2-two-running-sums](v2-two-running-sums/README.md) | Two running sums | `O(n)` | `O(1)` | [▶ animation](v2-two-running-sums/animation/index.html) |
