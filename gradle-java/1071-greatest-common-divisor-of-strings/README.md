# 1071. Greatest Common Divisor of Strings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/greatest-common-divisor-of-strings/)

## Problem

`t` divides `s` if `s` is `t` repeated some number of times. Return the largest string that divides both `str1` and `str2`, or `""`.

**Example**
```
"ABCABC", "ABC" → "ABC",   "ABABAB", "ABAB" → "AB",   "LEET", "CODE" → ""
```

**Constraints**
* `1 <= str1.length, str2.length <= 1000`; uppercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-beginnings](v1-try-all-beginnings/README.md) | Try all beginnings | `O(min(m, n) · (m + n))` | `O(m + n)` | [▶ animation](v1-try-all-beginnings/animation/index.html) |
| [v2-concatenation-check-gcd](v2-concatenation-check-gcd/README.md) | Concatenation check + gcd | `O(m + n)` | `O(m + n)` | [▶ animation](v2-concatenation-check-gcd/animation/index.html) |
