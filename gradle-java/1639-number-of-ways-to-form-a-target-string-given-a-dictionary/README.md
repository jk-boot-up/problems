# 1639. Number of Ways to Form a Target String Given a Dictionary

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-form-a-target-string-given-a-dictionary/)

## Problem

All `words` have the same length. Build `target` from left to right: each letter is taken from some word at column `k`, and afterwards only columns right of `k` may be used in any word. Return the number of ways modulo `10^9 + 7`.

**Example**
```
["acca","bbbb","caca"], "aba" → 6
["abba","baab"], "bab"        → 4
```

**Constraints**
* up to `1000` words of up to `1000` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-recursion](v1-memoized-recursion/README.md) | Memoized recursion | `O(W · L + L · T)` | `O(L · T)` | [▶ animation](v1-memoized-recursion/animation/index.html) |
| [v2-column-counts-and-one-row](v2-column-counts-and-one-row/README.md) | Column counts and one row | `O(W · L + L · T)` | `O(T)` | [▶ animation](v2-column-counts-and-one-row/animation/index.html) |
