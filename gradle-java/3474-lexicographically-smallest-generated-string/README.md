# 3474. Lexicographically Smallest Generated String

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographically-smallest-generated-string/)

## Problem

`str1` has length `n`, `str2` length `m`. A word of length `n + m - 1` is generated if, for every index `i`: with `str1[i] = 'T'`, the part of length `m` from `i` equals `str2`; with `'F'`, it does not. Return the lexicographically smallest generated word, or `""`.

**Example**
```
"TFTF", "ab"  → "ababa"
"TFTF", "abc" → ""
"F", "d"      → "a"
```

**Constraints**
* `1 <= n <= 10^4`, `1 <= m <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-letter-by-letter-with-going-back](v1-letter-by-letter-with-going-back/README.md) | Letter by letter with going back | `O(3^(n+m))` | `O(n + m)` | [▶ animation](v1-letter-by-letter-with-going-back/animation/index.html) |
| [v2-fill-then-repair](v2-fill-then-repair/README.md) | Fill, then repair | `O(n · m)` | `O(n + m)` | [▶ animation](v2-fill-then-repair/animation/index.html) |
