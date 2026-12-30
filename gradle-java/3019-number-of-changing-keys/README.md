# 3019. Number of Changing Keys

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-changing-keys/)

## Problem

A user typed the letters of `s`. Return how often the key changed; upper and lower case of the same letter use the same key.

**Example**
```
"aAbBcC"   → 2
"AaAaAaaA" → 0
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-convert-to-lower-case](v1-convert-to-lower-case/README.md) | Convert to lower case | `O(n)` | `O(n)` | [▶ animation](v1-convert-to-lower-case/animation/index.html) |
| [v2-ignore-the-case-bit](v2-ignore-the-case-bit/README.md) | Ignore the case bit | `O(n)` | `O(1)` | [▶ animation](v2-ignore-the-case-bit/animation/index.html) |
