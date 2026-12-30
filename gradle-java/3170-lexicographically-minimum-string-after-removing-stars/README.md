# 3170. Lexicographically Minimum String After Removing Stars

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/)

## Problem

Each `*` removes itself and one smallest letter to its left. Choose the letters so that the remaining string is lexicographically smallest, and return it.

**Example**
```
"aaba*" → "aab"
"abc"   → "abc"
```

**Constraints**
* `1 <= s.length <= 10^5`; all stars can be removed

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-to-the-left](v1-search-to-the-left/README.md) | Search to the left | `O(n²)` | `O(n)` | [▶ animation](v1-search-to-the-left/animation/index.html) |
| [v2-one-stack-per-letter](v2-one-stack-per-letter/README.md) | One stack per letter | `O(26 · n)` | `O(n)` | [▶ animation](v2-one-stack-per-letter/animation/index.html) |
