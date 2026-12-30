# 1611. Minimum One Bit Operations to Make Integers Zero

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero/)

## Problem

Two operations are allowed on the binary form of `n`: flip bit 0; or flip bit `i` if bit `i - 1` is 1 and all bits below it are 0. Return the fewest operations to reach 0.

**Example**
```
3 → 2   (11 → 01 → 00)
6 → 4   (110 → 010 → 011 → 001 → 000)
```

**Constraints**
* `0 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-over-the-highest-bit](v1-recursion-over-the-highest-bit/README.md) | Recursion over the highest bit | `O(log n)` | `O(log n)` | [▶ animation](v1-recursion-over-the-highest-bit/animation/index.html) |
| [v2-position-in-the-gray-code](v2-position-in-the-gray-code/README.md) | Position in the Gray code | `O(log n)` | `O(1)` | [▶ animation](v2-position-in-the-gray-code/animation/index.html) |
