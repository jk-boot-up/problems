# 2461. Maximum Sum of Distinct Subarrays With Length K

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/)

## Problem

Return the largest sum of a subarray of length `k` whose elements are all different, or 0.

**Example**
```
[1,5,4,2,9,9,9], k = 3 → 15
[4,4,4], k = 3         → 0
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-window](v1-check-every-window/README.md) | Check every window | `O(n · k)` | `O(k)` | [▶ animation](v1-check-every-window/animation/index.html) |
| [v2-window-that-shrinks-at-duplicates](v2-window-that-shrinks-at-duplicates/README.md) | Window that shrinks at duplicates | `O(n)` | `O(n)` | [▶ animation](v2-window-that-shrinks-at-duplicates/animation/index.html) |
