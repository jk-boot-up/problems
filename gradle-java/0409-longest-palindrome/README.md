# 409. Longest Palindrome

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindrome/)

## Problem

Given a string of upper- and lower-case letters, return the length of the longest palindrome that can be **built** from those letters.
Letters are case-sensitive (`"Aa"` is not a palindrome).

**Example**
```
"abccccdd" → 7   ("dccaccd")
"a"        → 1
```

**Constraints**
* `1 <= s.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-letters](v1-count-letters/README.md) | Count letters | `O(n)` | `O(1)` | [▶ animation](v1-count-letters/animation/index.html) |
| [v2-set-of-open-letters](v2-set-of-open-letters/README.md) | Set of open letters | `O(n)` | `O(1)` | [▶ animation](v2-set-of-open-letters/animation/index.html) |
