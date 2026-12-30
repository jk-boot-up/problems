# 3136. Valid Word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-word/)

## Problem

A word is valid if it has at least 3 characters, contains only letters and digits, and has at least one vowel and at least one consonant (upper or lower case).

**Example**
```
"234Adas" → true
"b3"      → false
"a3$e"    → false
```

**Constraints**
* `1 <= word.length <= 20`, letters, digits, `@`, `#`, `$`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-regular-expressions](v1-regular-expressions/README.md) | Regular expressions | `O(n)` | `O(1)` | [▶ animation](v1-regular-expressions/animation/index.html) |
| [v2-one-pass-with-flags](v2-one-pass-with-flags/README.md) | One pass with flags | `O(n)` | `O(1)` | [▶ animation](v2-one-pass-with-flags/animation/index.html) |
