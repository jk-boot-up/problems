# 673. Number of Longest Increasing Subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-longest-increasing-subsequence/)

## Problem

Return the number of **longest strictly increasing** subsequences of `nums`.

**Example**
```
[1,3,5,4,7] → 2   ([1,3,4,7] and [1,3,5,7])
[2,2,2,2,2] → 5   (each single element)
```

**Constraints**
* `1 <= nums.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-subsequences](v1-try-all-subsequences/README.md) | Try all subsequences | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-try-all-subsequences/animation/index.html) |
| [v2-length-and-count-dp](v2-length-and-count-dp/README.md) | Length and count DP | `O(n²)` | `O(n)` | [▶ animation](v2-length-and-count-dp/animation/index.html) |
