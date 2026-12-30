# 647. Palindromic Substrings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindromic-substrings/)

## Problem

Return how many substrings of `s` are palindromes (substrings at different positions count separately).

**Example**
```
"abc" → 3,   "aaa" → 6
```

**Constraints**
* `1 <= s.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-of-all-substrings](v1-table-of-all-substrings/README.md) | Table of all substrings | `O(n²)` | `O(n²)` | [▶ animation](v1-table-of-all-substrings/animation/index.html) |
| [v2-expand-around-centres](v2-expand-around-centres/README.md) | Expand around centres | `O(n²)` | `O(1)` | [▶ animation](v2-expand-around-centres/animation/index.html) |
