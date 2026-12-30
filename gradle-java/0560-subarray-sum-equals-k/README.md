# 560. Subarray Sum Equals K

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-sum-equals-k/)

## Problem

Return the number of contiguous subarrays of `nums` whose sum equals `k`.

**Example**
```
nums = [1,1,1], k = 2 → 2,   nums = [1,2,3], k = 3 → 2
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`; `-1000 <= nums[i] <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-every-start](v1-extend-every-start/README.md) | Extend every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-every-start/animation/index.html) |
| [v2-prefix-sums-hash-map](v2-prefix-sums-hash-map/README.md) | Prefix sums + hash map | `O(n)` | `O(n)` | [▶ animation](v2-prefix-sums-hash-map/animation/index.html) |
