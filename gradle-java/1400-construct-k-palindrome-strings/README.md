# 1400. Construct K Palindrome Strings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-k-palindrome-strings/)

## Problem

Return whether all characters of `s` can be used to build exactly `k` non-empty palindromes.

**Example**
```
"annabelle", k = 2 → true    ("anna", "elble")
"leetcode", k = 3  → false
"true", k = 4      → true
```

**Constraints**
* `1 <= s.length, k <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-letters](v1-sort-the-letters/README.md) | Sort the letters | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-letters/animation/index.html) |
| [v2-count-odd-letters](v2-count-odd-letters/README.md) | Count odd letters | `O(n)` | `O(1)` | [▶ animation](v2-count-odd-letters/animation/index.html) |
