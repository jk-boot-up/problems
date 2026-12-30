# 10. Regular Expression Matching

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/regular-expression-matching/)

## Problem

Implement full-string regular expression matching with `.` (any single character) and `*` (zero or more of the preceding element).

**Example**
```
s = "aa",  p = "a"     → false
s = "aa",  p = "a*"    → true
s = "ab",  p = ".*"    → true
s = "aab", p = "c*a*b" → true
```

**Constraints**
* `1 <= s.length <= 20`; `1 <= p.length <= 20`; every `*` follows a valid character.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(2^(m+n))` | `O(m + n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-bottom-up-dp](v2-bottom-up-dp/README.md) | Bottom-up DP | `O(m·n)` | `O(m·n)` | [▶ animation](v2-bottom-up-dp/animation/index.html) |
