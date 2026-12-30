# 507. Perfect Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/perfect-number/)

## Problem

Return whether `num` equals the sum of its positive divisors without the number itself.

**Example**
```
28 → true   (1 + 2 + 4 + 7 + 14)
7  → false
```

**Constraints**
* `1 <= num <= 10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-divisor-pairs](v1-add-up-divisor-pairs/README.md) | Add up divisor pairs | `O(√num)` | `O(1)` | [▶ animation](v1-add-up-divisor-pairs/animation/index.html) |
| [v2-euclid-s-formula](v2-euclid-s-formula/README.md) | Euclid's formula | `O(log num)` | `O(1)` | [▶ animation](v2-euclid-s-formula/animation/index.html) |
