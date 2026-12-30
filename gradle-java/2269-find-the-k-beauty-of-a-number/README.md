# 2269. Find the K-Beauty of a Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-k-beauty-of-a-number/)

## Problem

Return how many substrings of length `k` of the number `num` are divisors of `num`. Leading zeros are allowed, 0 is not a divisor.

**Example**
```
num = 240, k = 2    → 2   (24, 40)
num = 430043, k = 2 → 2   (43 twice)
```

**Constraints**
* `1 <= num <= 10^9`, `1 <= k <= number of digits`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cut-substrings](v1-cut-substrings/README.md) | Cut substrings | `O(k · log num)` | `O(log num)` | [▶ animation](v1-cut-substrings/animation/index.html) |
| [v2-cut-windows-with-modulo](v2-cut-windows-with-modulo/README.md) | Cut windows with modulo | `O(log num)` | `O(1)` | [▶ animation](v2-cut-windows-with-modulo/animation/index.html) |
