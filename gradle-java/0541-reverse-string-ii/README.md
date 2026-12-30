# 541. Reverse String II

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-string-ii/)

## Problem

For every `2k` letters from the start, reverse the first `k`. At the end, if fewer than `k` letters are left, reverse them all.

**Example**
```
"abcdefg", k = 2 → "bacdfeg"
"abcd", k = 2    → "bacd"
```

**Constraints**
* `1 <= s.length, k <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-the-result-piece-by-piece](v1-build-the-result-piece-by-piece/README.md) | Build the result piece by piece | `O(n)` | `O(n)` | [▶ animation](v1-build-the-result-piece-by-piece/animation/index.html) |
| [v2-reverse-in-blocks](v2-reverse-in-blocks/README.md) | Reverse in blocks | `O(n)` | `O(n)` | [▶ animation](v2-reverse-in-blocks/animation/index.html) |
