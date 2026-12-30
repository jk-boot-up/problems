# 233. Number of Digit One

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-digit-one/)

## Problem

Return how often the digit 1 occurs in all numbers from 0 to `n`.

**Example**
```
13 → 6   (1, 10, 11 twice, 12, 13)
0  → 0
```

**Constraints**
* `0 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-every-number](v1-look-at-every-number/README.md) | Look at every number | `O(n log n)` | `O(1)` | [▶ animation](v1-look-at-every-number/animation/index.html) |
| [v2-count-per-decimal-position](v2-count-per-decimal-position/README.md) | Count per decimal position | `O(log n)` | `O(1)` | [▶ animation](v2-count-per-decimal-position/animation/index.html) |
