# 342. Power of Four

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-of-four/)

## Problem

Return `true` if `n` is a power of four.

**Example**
```
16 → true
5  → false
1  → true
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-divide-by-four](v1-divide-by-four/README.md) | Divide by four | `O(log n)` | `O(1)` | [▶ animation](v1-divide-by-four/animation/index.html) |
| [v2-single-bit-at-an-even-position](v2-single-bit-at-an-even-position/README.md) | Single bit at an even position | `O(1)` | `O(1)` | [▶ animation](v2-single-bit-at-an-even-position/animation/index.html) |
