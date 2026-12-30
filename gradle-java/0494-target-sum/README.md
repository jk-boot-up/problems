# 494. Target Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/target-sum/)

## Problem

Put `+` or `-` in front of every number of `nums` so the expression evaluates to `target`. Return the number of ways.

**Example**
```
nums = [1,1,1,1,1], target = 3 → 5
nums = [1], target = 1          → 1
```

**Constraints**
* `1 <= nums.length <= 20`; `0 <= nums[i] <= 1000`; `-1000 <= target <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-both-signs](v1-try-both-signs/README.md) | Try both signs | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-try-both-signs/animation/index.html) |
| [v2-map-of-reachable-sums](v2-map-of-reachable-sums/README.md) | Map of reachable sums | `O(n · S)` | `O(S)` | [▶ animation](v2-map-of-reachable-sums/animation/index.html) |
| [v3-subset-count-dp](v3-subset-count-dp/README.md) | Subset-count DP | `O(n · S)` | `O(S)` | [▶ animation](v3-subset-count-dp/animation/index.html) |
