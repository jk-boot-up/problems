# 698. Partition to K Equal Sum Subsets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/)

## Problem

Return whether `nums` can be divided into `k` non-empty subsets with equal sums.

**Example**
```
[4,3,2,3,5,2,1], k = 4 → true
[1,2,3,4], k = 3       → false
```

**Constraints**
* `1 <= k <= nums.length <= 16`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-backtracking-into-k-buckets](v1-backtracking-into-k-buckets/README.md) | Backtracking into k buckets | `O(k^n)` | `O(n + k)` | [▶ animation](v1-backtracking-into-k-buckets/animation/index.html) |
| [v2-bitmask-dp](v2-bitmask-dp/README.md) | Bitmask DP | `O(n · 2^n)` | `O(2^n)` | [▶ animation](v2-bitmask-dp/animation/index.html) |
