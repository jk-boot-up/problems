# 2444. Count Subarrays With Fixed Bounds

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/)

## Problem

Return the number of contiguous subarrays of `nums` whose minimum is `minK` and whose maximum is `maxK`.

**Example**
```
[1,3,5,2,7,5], minK = 1, maxK = 5 → 2
[1,1,1,1],     minK = 1, maxK = 1 → 10
```

**Constraints**
* `2 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-running-minimum-and-maximum](v1-running-minimum-and-maximum/README.md) | Running minimum and maximum | `O(n²)` | `O(1)` | [▶ animation](v1-running-minimum-and-maximum/animation/index.html) |
| [v2-three-last-positions](v2-three-last-positions/README.md) | Three last positions | `O(n)` | `O(1)` | [▶ animation](v2-three-last-positions/animation/index.html) |
