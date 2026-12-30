# 263. Ugly Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ugly-number/)

## Problem

An **ugly number** is a positive integer whose only prime factors are 2, 3 and 5. Return `true` if `n` is ugly. (1 counts as ugly.)

**Example**
```
6  → true   (2 × 3)
1  → true
14 → false  (has the factor 7)
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-find-all-prime-factors](v1-find-all-prime-factors/README.md) | Find all prime factors | `O(√n)` | `O(1)` | [▶ animation](v1-find-all-prime-factors/animation/index.html) |
| [v2-divide-out-2-3-and-5](v2-divide-out-2-3-and-5/README.md) | Divide out 2, 3 and 5 | `O(log n)` | `O(1)` | [▶ animation](v2-divide-out-2-3-and-5/animation/index.html) |
