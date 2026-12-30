# 3318. Find X-Sum of All K-Long Subarrays I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-x-sum-of-all-k-long-subarrays-i/)

## Problem

For the x-sum of an array, keep only all occurrences of its `x` most frequent values (for equal counts, the larger value is more important) and add them up. Return the x-sum of every subarray of length `k`.

**Example**
```
[1,1,2,2,3,4,2,3], k = 6, x = 2 → [6,10,12]
[3,8,7,8,7,5], k = 2, x = 2     → [11,15,15,15,12]
```

**Constraints**
* `1 <= n <= 50`, values up to `50`, `1 <= x <= k <= n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-window](v1-count-every-window/README.md) | Count every window | `O(n · (k + 50 · x))` | `O(1)` | [▶ animation](v1-count-every-window/animation/index.html) |
| [v2-two-sorted-sets](v2-two-sorted-sets/README.md) | Two sorted sets | `O(n log k)` | `O(k)` | [▶ animation](v2-two-sorted-sets/animation/index.html) |
