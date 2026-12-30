# 801. Minimum Swaps To Make Sequences Increasing

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-swaps-to-make-sequences-increasing/)

## Problem

One operation swaps `nums1[i]` with `nums2[i]`. Return the fewest operations that make both arrays strictly increasing (always possible).

**Example**
```
[1,3,5,4], [1,2,3,7]       → 1
[0,3,5,8,9], [2,1,4,6,9]   → 1
```

**Constraints**
* `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-both-choices](v1-try-both-choices/README.md) | Try both choices | `O(2^n)` | `O(n)` | [▶ animation](v1-try-both-choices/animation/index.html) |
| [v2-swapped-or-not](v2-swapped-or-not/README.md) | Swapped or not | `O(n)` | `O(1)` | [▶ animation](v2-swapped-or-not/animation/index.html) |
