# 172. Factorial Trailing Zeroes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/factorial-trailing-zeroes/)

## Problem

Return the number of trailing zeroes in `n!`.

**Example**
```
3 → 0 (6),   5 → 1 (120),   0 → 0,   25 → 6
```

**Constraints**
* `0 <= n <= 10^4`

**Follow-up:** logarithmic time.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-fives-of-each-number](v1-count-the-fives-of-each-number/README.md) | Count the fives of each number | `O(n)` | `O(1)` | [▶ animation](v1-count-the-fives-of-each-number/animation/index.html) |
| [v2-count-factors-of-five](v2-count-factors-of-five/README.md) | Count factors of five | `O(log n)` | `O(1)` | [▶ animation](v2-count-factors-of-five/animation/index.html) |
