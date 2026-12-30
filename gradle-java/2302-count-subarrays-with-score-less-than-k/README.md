# 2302. Count Subarrays With Score Less Than K

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/)

## Problem

The score of a subarray is its sum times its length. Return the number of subarrays with a score strictly less than `k`.

**Example**
```
[2,1,4,3,5], k = 10 → 6
[1,1,1], k = 5      → 5
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^15`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-prefix-sums-and-binary-search](v1-prefix-sums-and-binary-search/README.md) | Prefix sums and binary search | `O(n log n)` | `O(n)` | [▶ animation](v1-prefix-sums-and-binary-search/animation/index.html) |
| [v2-shrink-while-the-score-is-too-high](v2-shrink-while-the-score-is-too-high/README.md) | Shrink while the score is too high | `O(n)` | `O(1)` | [▶ animation](v2-shrink-while-the-score-is-too-high/animation/index.html) |
