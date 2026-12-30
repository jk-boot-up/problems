# 7. Reverse Integer

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-integer/)

## Problem

Reverse the digits of a signed 32-bit integer `x`. If the result overflows the 32-bit range, return 0. Assume no 64-bit integers are
available.

**Example**
```
123 → 321,   -123 → -321,   120 → 21,   1534236469 → 0
```

**Constraints**
* `-2^31 <= x <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-reverse-the-text](v1-reverse-the-text/README.md) | Reverse the text | `O(log x)` | `O(log x)` | [▶ animation](v1-reverse-the-text/animation/index.html) |
| [v2-digit-popping-with-overflow-check](v2-digit-popping-with-overflow-check/README.md) | Digit popping with overflow check | `O(log x)` | `O(1)` | [▶ animation](v2-digit-popping-with-overflow-check/animation/index.html) |
