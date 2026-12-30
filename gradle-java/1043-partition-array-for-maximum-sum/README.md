# 1043. Partition Array for Maximum Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-for-maximum-sum/)

## Problem

Divide `arr` into consecutive parts of length at most `k`; every element becomes the maximum of its part. Return the largest possible sum.

**Example**
```
[1,15,7,9,2,5,10], k = 3 → 84   (15,15,15,9,10,10,10)
[1], k = 1               → 1
```

**Constraints**
* `1 <= k <= n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-division](v1-try-every-division/README.md) | Try every division | `O(2^n)` | `O(n)` | [▶ animation](v1-try-every-division/animation/index.html) |
| [v2-dp-over-the-last-part](v2-dp-over-the-last-part/README.md) | DP over the last part | `O(n · k)` | `O(n)` | [▶ animation](v2-dp-over-the-last-part/animation/index.html) |
