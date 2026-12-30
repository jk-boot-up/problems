# 2384. Largest Palindromic Number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-palindromic-number/)

## Problem

Form the largest possible palindrome from some digits of `num`, without a leading zero.

**Example**
```
"444947137" → "7449447"
"00009"     → "9"
```

**Constraints**
* `1 <= num.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-digits](v1-sort-the-digits/README.md) | Sort the digits | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-digits/animation/index.html) |
| [v2-pairs-outside-largest-digit-in-the-middle](v2-pairs-outside-largest-digit-in-the-middle/README.md) | Pairs outside, largest digit in the middle | `O(n)` | `O(n)` | [▶ animation](v2-pairs-outside-largest-digit-in-the-middle/animation/index.html) |
