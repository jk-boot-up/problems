# 2537. Count the Number of Good Subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-good-subarrays/)

## Problem

A subarray is good if it contains at least `k` pairs of equal elements at different indices. Return the number of good subarrays.

**Example**
```
[1,1,1,1,1], k = 10    → 1
[3,1,4,3,2,2,4], k = 2 → 4
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(n)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-smallest-window-with-k-pairs](v2-smallest-window-with-k-pairs/README.md) | Smallest window with k pairs | `O(n)` | `O(n)` | [▶ animation](v2-smallest-window-with-k-pairs/animation/index.html) |
