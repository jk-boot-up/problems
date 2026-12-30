# 686. Repeated String Match

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/repeated-string-match/)

## Problem

Return how often `a` must be repeated so that `b` is a substring of the result, or -1.

**Example**
```
a = "abcd", b = "cdabcdab" → 3
a = "a", b = "aa"          → 2
```

**Constraints**
* up to `10^4` letters each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-repeat-and-search](v1-repeat-and-search/README.md) | Repeat and search | `O((n + m) · m)` | `O(n + m)` | [▶ animation](v1-repeat-and-search/animation/index.html) |
| [v2-kmp-on-a-circular-text](v2-kmp-on-a-circular-text/README.md) | KMP on a circular text | `O(n + m)` | `O(m)` | [▶ animation](v2-kmp-on-a-circular-text/animation/index.html) |
