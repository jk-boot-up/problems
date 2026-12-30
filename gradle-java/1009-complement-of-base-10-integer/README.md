# 1009. Complement of Base 10 Integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/complement-of-base-10-integer/)

## Problem

The complement flips every bit of a number's binary representation (without leading zeros). Return the complement of `n`.

**Example**
```
5 (101) → 2 (010),   7 (111) → 0,   10 (1010) → 5 (0101),   0 → 1
```

**Constraints**
* `0 <= n < 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-turn-each-bit-around](v1-turn-each-bit-around/README.md) | Turn each bit around | `O(log n)` | `O(1)` | [▶ animation](v1-turn-each-bit-around/animation/index.html) |
| [v2-all-ones-mask](v2-all-ones-mask/README.md) | All-ones mask | `O(log n)` | `O(1)` | [▶ animation](v2-all-ones-mask/animation/index.html) |
