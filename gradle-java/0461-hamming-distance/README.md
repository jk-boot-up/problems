# 461. Hamming Distance

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/hamming-distance/)

## Problem

Return the number of bit positions where `x` and `y` differ.

**Example**
```
x = 1, y = 4 → 2   (0001 vs 0100)
x = 3, y = 1 → 1
```

**Constraints**
* `0 <= x, y <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-the-last-bits](v1-compare-the-last-bits/README.md) | Compare the last bits | `O(1)` | `O(1)` | [▶ animation](v1-compare-the-last-bits/animation/index.html) |
| [v2-xor-and-count-bits](v2-xor-and-count-bits/README.md) | XOR and count bits | `O(1)` | `O(1)` | [▶ animation](v2-xor-and-count-bits/animation/index.html) |
