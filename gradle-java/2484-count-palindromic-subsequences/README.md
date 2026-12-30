# 2484. Count Palindromic Subsequences

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-palindromic-subsequences/)

## Problem

Given a string of digits `s`, return the number of its palindromic subsequences of length 5, modulo `10^9 + 7`. Different positions count separately.

**Example**
```
"103301"      → 2
"0000000"     → 21
"9999900000"  → 2
```

**Constraints**
* `1 <= s.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-range-dp-by-palindrome-length](v1-range-dp-by-palindrome-length/README.md) | Range DP by palindrome length | `O(n²)` | `O(n²)` | [▶ animation](v1-range-dp-by-palindrome-length/animation/index.html) |
| [v2-pairs-before-and-after-the-middle](v2-pairs-before-and-after-the-middle/README.md) | Pairs before and after the middle | `O(100 · n)` | `O(100)` | [▶ animation](v2-pairs-before-and-after-the-middle/animation/index.html) |
