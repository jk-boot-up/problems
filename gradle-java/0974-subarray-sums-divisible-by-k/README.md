# 974. Subarray Sums Divisible by K

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-sums-divisible-by-k/)

## Problem

Return the number of non-empty contiguous subarrays whose sum is divisible by `k`.

**Example**
```
[4,5,0,-2,-3,1], k = 5 → 7
[5], k = 9             → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, `2 <= k <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-subarrays](v1-all-subarrays/README.md) | All subarrays | `O(n²)` | `O(1)` | [▶ animation](v1-all-subarrays/animation/index.html) |
| [v2-prefix-remainders](v2-prefix-remainders/README.md) | Prefix remainders | `O(n)` | `O(k)` | [▶ animation](v2-prefix-remainders/animation/index.html) |
