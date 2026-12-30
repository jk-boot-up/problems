# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)

## Problem

Return the number of subarrays of length `k` whose average is at least `threshold`.

**Example**
```
[2,2,2,2,5,5,5,8], k = 3, threshold = 4          → 3
[11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5 → 6
```

**Constraints**
* `1 <= k <= arr.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-each-window](v1-add-up-each-window/README.md) | Add up each window | `O(n · k)` | `O(1)` | [▶ animation](v1-add-up-each-window/animation/index.html) |
| [v2-prefix-sums](v2-prefix-sums/README.md) | Prefix sums | `O(n)` | `O(n)` | [▶ animation](v2-prefix-sums/animation/index.html) |
| [v3-compare-sums-not-averages](v3-compare-sums-not-averages/README.md) | Compare sums, not averages | `O(n)` | `O(1)` | [▶ animation](v3-compare-sums-not-averages/animation/index.html) |
