# 873. Length of Longest Fibonacci Subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/)

## Problem

`arr` is strictly increasing. Return the length of the longest subsequence of at least three elements in which each element from the third on is the sum of the two before it, or 0.

**Example**
```
[1,2,3,4,5,6,7,8]   → 5   (1,2,3,5,8)
[1,3,7,11,12,14,18] → 3
```

**Constraints**
* `3 <= arr.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-follow-every-starting-pair](v1-follow-every-starting-pair/README.md) | Follow every starting pair | `O(n² log V)` | `O(n)` | [▶ animation](v1-follow-every-starting-pair/animation/index.html) |
| [v2-dp-over-the-last-two-elements](v2-dp-over-the-last-two-elements/README.md) | DP over the last two elements | `O(n²)` | `O(n²)` | [▶ animation](v2-dp-over-the-last-two-elements/animation/index.html) |
