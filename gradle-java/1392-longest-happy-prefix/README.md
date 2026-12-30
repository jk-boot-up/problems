# 1392. Longest Happy Prefix

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-happy-prefix/)

## Problem

A happy prefix is a non-empty prefix of `s` that is also a suffix, but not the whole string. Return the longest one, or `""`.

**Example**
```
"level"  → "l"
"ababab" → "abab"
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-every-length](v1-compare-every-length/README.md) | Compare every length | `O(n²)` | `O(1)` | [▶ animation](v1-compare-every-length/animation/index.html) |
| [v2-rolling-hash](v2-rolling-hash/README.md) | Rolling hash | `O(n)` | `O(1)` | [▶ animation](v2-rolling-hash/animation/index.html) |
| [v3-prefix-function](v3-prefix-function/README.md) | Prefix function | `O(n)` | `O(n)` | [▶ animation](v3-prefix-function/animation/index.html) |
