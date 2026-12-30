# 321. Create Maximum Number

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/create-maximum-number/)

## Problem

`nums1` and `nums2` hold the digits of two numbers. Create the largest number with `k` digits taken from both, keeping the order of digits within each array. Return its digits.

**Example**
```
[3,4,6,5], [9,1,2,5,8,3], k = 5 → [9,8,6,5,3]
[6,7], [6,0,4], k = 5           → [6,7,6,0,4]
[3,9], [8,9], k = 3             → [9,8,9]
```

**Constraints**
* `1 <= m, n <= 500`, `1 <= k <= m + n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-selections](v1-try-all-selections/README.md) | Try all selections | `O(2^(m + n))` | `O(k)` | [▶ animation](v1-try-all-selections/animation/index.html) |
| [v2-best-subsequences-then-merge](v2-best-subsequences-then-merge/README.md) | Best subsequences, then merge | `O(k · (m + n + k²))` | `O(m + n + k)` | [▶ animation](v2-best-subsequences-then-merge/animation/index.html) |
