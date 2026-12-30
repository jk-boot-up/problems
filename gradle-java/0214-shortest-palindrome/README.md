# 214. Shortest Palindrome

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-palindrome/)

## Problem

Add characters in front of `s` to make it a palindrome. Return the shortest possible result.

**Example**
```
"aacecaaa" → "aaacecaaa"
"abcd"     → "dcbabcd"
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-prefix](v1-test-every-prefix/README.md) | Test every prefix | `O(n²)` | `O(n)` | [▶ animation](v1-test-every-prefix/animation/index.html) |
| [v2-kmp-on-s-reverse](v2-kmp-on-s-reverse/README.md) | KMP on s + reverse | `O(n)` | `O(n)` | [▶ animation](v2-kmp-on-s-reverse/animation/index.html) |
