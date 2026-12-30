# 583. Delete Operation for Two Strings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-operation-for-two-strings/)

## Problem

Return the minimum number of single-character deletions (from either string) needed to make `word1` and `word2` equal.

**Example**
```
"sea", "eat"       → 2   (delete 's' and 't')
"leetcode", "etco" → 4
```

**Constraints**
* `1 <= length <= 500`, lower-case letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-of-deletions](v1-table-of-deletions/README.md) | Table of deletions | `O(m · n)` | `O(m · n)` | [▶ animation](v1-table-of-deletions/animation/index.html) |
| [v2-longest-common-subsequence](v2-longest-common-subsequence/README.md) | Longest common subsequence | `O(mn)` | `O(n)` | [▶ animation](v2-longest-common-subsequence/animation/index.html) |
