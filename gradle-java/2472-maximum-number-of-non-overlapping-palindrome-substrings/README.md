# 2472. Maximum Number of Non-overlapping Palindrome Substrings

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-non-overlapping-palindrome-substrings/)

## Problem

Choose substrings of `s` that do not overlap, are palindromes, and have at least `k` letters. Return the largest possible number of them.

**Example**
```
"abaccdbbd", k = 3 → 2   ("aba", "dbbd")
"adbcda", k = 2    → 0
```

**Constraints**
* `1 <= k <= s.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-prefixes-with-a-palindrome-table](v1-dp-over-prefixes-with-a-palindrome-table/README.md) | DP over prefixes with a palindrome table | `O(n²)` | `O(n²)` | [▶ animation](v1-dp-over-prefixes-with-a-palindrome-table/animation/index.html) |
| [v2-take-the-palindrome-that-ends-first](v2-take-the-palindrome-that-ends-first/README.md) | Take the palindrome that ends first | `O(n · k)` | `O(1)` | [▶ animation](v2-take-the-palindrome-that-ends-first/animation/index.html) |
