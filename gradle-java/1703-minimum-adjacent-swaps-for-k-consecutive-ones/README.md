# 1703. Minimum Adjacent Swaps for K Consecutive Ones

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/)

## Problem

`nums` contains only 0 and 1. A move swaps two neighbours. Return the fewest moves so that `k` ones stand next to each other.

**Example**
```
[1,0,0,1,0,1], k = 2     → 1
[1,0,0,0,0,0,1,1], k = 3 → 5
[1,1,0,1], k = 2         → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= number of ones`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-every-window](v1-add-up-every-window/README.md) | Add up every window | `O(n · k)` | `O(n)` | [▶ animation](v1-add-up-every-window/animation/index.html) |
| [v2-median-with-prefix-sums](v2-median-with-prefix-sums/README.md) | Median with prefix sums | `O(n)` | `O(n)` | [▶ animation](v2-median-with-prefix-sums/animation/index.html) |
