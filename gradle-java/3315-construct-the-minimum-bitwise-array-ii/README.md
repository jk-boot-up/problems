# 3315. Construct the Minimum Bitwise Array II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/)

## Problem

For each prime number `x` in `nums`, find the smallest `a` with `a OR (a + 1) = x`, or `-1` if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-to-remove-each-bit](v1-try-to-remove-each-bit/README.md) | Try to remove each bit | `O(30 · n)` | `O(1)` | [▶ animation](v1-try-to-remove-each-bit/animation/index.html) |
| [v2-remove-one-of-the-last-ones](v2-remove-one-of-the-last-ones/README.md) | Remove one of the last ones | `O(n)` | `O(1)` | [▶ animation](v2-remove-one-of-the-last-ones/animation/index.html) |
