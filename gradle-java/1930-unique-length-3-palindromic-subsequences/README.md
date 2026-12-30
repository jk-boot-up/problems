# 1930. Unique Length-3 Palindromic Subsequences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-length-3-palindromic-subsequences/)

## Problem

Return how many different palindromes of length 3 are subsequences of `s`.

**Example**
```
"aabca"   → 3   (aba, aaa, aca)
"adc"     → 0
"bbcbaba" → 4
```

**Constraints**
* `3 <= s.length <= 10^5`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-first-and-last-occurrence](v1-first-and-last-occurrence/README.md) | First and last occurrence | `O(26 · n)` | `O(1)` | [▶ animation](v1-first-and-last-occurrence/animation/index.html) |
| [v2-letters-on-both-sides](v2-letters-on-both-sides/README.md) | Letters on both sides | `O(n)` | `O(1)` | [▶ animation](v2-letters-on-both-sides/animation/index.html) |
