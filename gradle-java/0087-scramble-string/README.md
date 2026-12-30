# 87. Scramble String

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/scramble-string/)

## Problem

A string is scrambled by splitting it into two non-empty parts, optionally swapping them, and scrambling each part recursively. Return
`true` if `s2` is a scrambled string of `s1`.

**Example**
```
"great", "rgeat" → true,   "abcde", "caebd" → false,   "a", "a" → true
```

**Constraints**
* `1 <= s1.length <= 30`; `s2.length == s1.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-recursion-with-pruning](v1-memoized-recursion-with-pruning/README.md) | Memoized recursion with pruning | `O(n⁴)` | `O(n³)` | [▶ animation](v1-memoized-recursion-with-pruning/animation/index.html) |
| [v2-table-by-length](v2-table-by-length/README.md) | Table by length | `O(n⁴)` | `O(n³)` | [▶ animation](v2-table-by-length/animation/index.html) |
