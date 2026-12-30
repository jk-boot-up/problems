# 516. Longest Palindromic Subsequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindromic-subsequence/)

## Problem

Return the length of the longest **palindromic subsequence** of `s`.

**Example**
```
"bbbab" → 4 ("bbbb"),   "cbbd" → 2 ("bb")
```

**Constraints**
* `1 <= s.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-from-both-ends](v1-recursion-from-both-ends/README.md) | Recursion from both ends | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-recursion-from-both-ends/animation/index.html) |
| [v2-interval-dp](v2-interval-dp/README.md) | Interval DP | `O(n²)` | `O(n²)` | [▶ animation](v2-interval-dp/animation/index.html) |
