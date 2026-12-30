# 273. Integer to English Words

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/integer-to-english-words/)

## Problem

Convert a non-negative integer to its English words representation.

**Example**
```
123        → "One Hundred Twenty Three"
12345      → "Twelve Thousand Three Hundred Forty Five"
1234567    → "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**Constraints**
* `0 <= num <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-by-the-largest-unit](v1-recursion-by-the-largest-unit/README.md) | Recursion by the largest unit | `O(1)` | `O(1)` | [▶ animation](v1-recursion-by-the-largest-unit/animation/index.html) |
| [v2-three-digit-groups](v2-three-digit-groups/README.md) | Three-digit groups | `O(1)` | `O(1)` | [▶ animation](v2-three-digit-groups/animation/index.html) |
