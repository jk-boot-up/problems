# 2962. Count Subarrays Where Max Element Appears at Least K Times

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/)

## Problem

Return the number of subarrays that contain the maximum of the whole array at least `k` times.

**Example**
```
[1,3,2,3,3], k = 2 → 6
[1,4,2,1], k = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-list-of-the-positions](v1-list-of-the-positions/README.md) | List of the positions | `O(n)` | `O(n)` | [▶ animation](v1-list-of-the-positions/animation/index.html) |
| [v2-count-the-valid-starts](v2-count-the-valid-starts/README.md) | Count the valid starts | `O(n)` | `O(1)` | [▶ animation](v2-count-the-valid-starts/animation/index.html) |
