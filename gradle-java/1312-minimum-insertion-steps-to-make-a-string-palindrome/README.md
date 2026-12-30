# 1312. Minimum Insertion Steps to Make a String Palindrome

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/)

## Problem

In one step, insert any character at any position. Return the fewest steps to make `s` a palindrome.

**Example**
```
"zzazz"    → 0
"mbadm"    → 2
"leetcode" → 5
```

**Constraints**
* `1 <= s.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-longest-common-subsequence-with-the-reverse](v1-longest-common-subsequence-with-the-reverse/README.md) | Longest common subsequence with the reverse | `O(n²)` | `O(n²)` | [▶ animation](v1-longest-common-subsequence-with-the-reverse/animation/index.html) |
| [v2-interval-dp-in-one-row](v2-interval-dp-in-one-row/README.md) | Interval DP in one row | `O(n²)` | `O(n)` | [▶ animation](v2-interval-dp-in-one-row/animation/index.html) |
