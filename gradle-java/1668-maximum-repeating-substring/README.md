# 1668. Maximum Repeating Substring

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-repeating-substring/)

## Problem

Return the largest `k` for which `word` repeated `k` times is a substring of `sequence` (0 if the word does not occur).

**Example**
```
"ababc", "ab" → 2
"ababc", "ba" → 1
"ababc", "ac" → 0
```

**Constraints**
* up to `100` letters each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-append-and-search](v1-append-and-search/README.md) | Append and search | `O(n³ / m)` | `O(n)` | [▶ animation](v1-append-and-search/animation/index.html) |
| [v2-kmp-and-run-lengths](v2-kmp-and-run-lengths/README.md) | KMP and run lengths | `O(n + m)` | `O(n + m)` | [▶ animation](v2-kmp-and-run-lengths/animation/index.html) |
