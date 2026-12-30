# 1390. Four Divisors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/four-divisors/)

## Problem

Return the sum of all divisors of those numbers in `nums` that have exactly four divisors.

**Example**
```
[21,4,7]    → 32   (1 + 3 + 7 + 21)
[21,21]     → 64
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`, `1 <= nums[i] <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-trial-division](v1-trial-division/README.md) | Trial division | `O(n · √V)` | `O(1)` | [▶ animation](v1-trial-division/animation/index.html) |
| [v2-sieve-of-divisor-sums](v2-sieve-of-divisor-sums/README.md) | Sieve of divisor sums | `O(V log V + n)` | `O(V)` | [▶ animation](v2-sieve-of-divisor-sums/animation/index.html) |
