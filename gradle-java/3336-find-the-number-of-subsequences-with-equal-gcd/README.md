# 3336. Find the Number of Subsequences With Equal GCD

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-number-of-subsequences-with-equal-gcd/)

## Problem

Count the pairs of non-empty subsequences of `nums` that have no index in common and the same greatest common divisor, modulo `10^9 + 7`. The order of the two matters.

**Example**
```
[1,2,3,4]  → 10
[10,20,30] → 2
[1,1,1,1]  → 50
```

**Constraints**
* `1 <= nums.length, nums[i] <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-assignments](v1-try-all-assignments/README.md) | Try all assignments | `O(3^n)` | `O(n)` | [▶ animation](v1-try-all-assignments/animation/index.html) |
| [v2-dp-over-both-divisors](v2-dp-over-both-divisors/README.md) | DP over both divisors | `O(n · V²)` | `O(V²)` | [▶ animation](v2-dp-over-both-divisors/animation/index.html) |
