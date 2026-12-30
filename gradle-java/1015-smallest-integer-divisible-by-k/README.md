# 1015. Smallest Integer Divisible by K

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-integer-divisible-by-k/)

## Problem

Return the length of the smallest number that consists only of the digit 1 and is divisible by `k`, or -1.

**Example**
```
1 → 1
2 → -1
3 → 3   (111)
```

**Constraints**
* `1 <= k <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remember-all-remainders](v1-remember-all-remainders/README.md) | Remember all remainders | `O(k)` | `O(k)` | [▶ animation](v1-remember-all-remainders/animation/index.html) |
| [v2-follow-the-remainder](v2-follow-the-remainder/README.md) | Follow the remainder | `O(k)` | `O(1)` | [▶ animation](v2-follow-the-remainder/animation/index.html) |
