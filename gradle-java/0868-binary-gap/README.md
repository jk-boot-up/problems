# 868. Binary Gap

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-gap/)

## Problem

Return the longest distance between two adjacent 1s in the binary form of `n`, or 0 if there are fewer than two. Only 0s may lie between adjacent 1s.

**Example**
```
22 (10110) → 2
8 (1000)   → 0
5 (101)    → 2
```

**Constraints**
* `1 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-bit](v1-check-every-bit/README.md) | Check every bit | `O(log n)` | `O(1)` | [▶ animation](v1-check-every-bit/animation/index.html) |
| [v2-jump-from-one-bit-to-the-next](v2-jump-from-one-bit-to-the-next/README.md) | Jump from one bit to the next | `O(log n)` | `O(1)` | [▶ animation](v2-jump-from-one-bit-to-the-next/animation/index.html) |
