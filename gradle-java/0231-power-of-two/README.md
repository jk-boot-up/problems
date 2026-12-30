# 231. Power of Two

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-of-two/)

## Problem

Return `true` if `n` is a power of two, that is `n == 2^x` for some integer `x >= 0`.

**Example**
```
1  → true   (2^0)
16 → true
3  → false
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-halve-repeatedly](v1-halve-repeatedly/README.md) | Halve repeatedly | `O(log n)` | `O(1)` | [▶ animation](v1-halve-repeatedly/animation/index.html) |
| [v2-clear-the-lowest-set-bit](v2-clear-the-lowest-set-bit/README.md) | Clear the lowest set bit | `O(1)` | `O(1)` | [▶ animation](v2-clear-the-lowest-set-bit/animation/index.html) |
