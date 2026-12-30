# 1399. Count Largest Group

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-largest-group/)

## Problem

The numbers from 1 to `n` are grouped by their digit sum. Return how many groups have the largest size.

**Example**
```
13 → 4   ([1,10], [2,11], [3,12], [4,13])
2  → 2
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-digit-sum-of-every-number](v1-digit-sum-of-every-number/README.md) | Digit sum of every number | `O(n log n)` | `O(log n)` | [▶ animation](v1-digit-sum-of-every-number/animation/index.html) |
| [v2-count-by-digits](v2-count-by-digits/README.md) | Count by digits | `O(log² n)` | `O(log n)` | [▶ animation](v2-count-by-digits/animation/index.html) |
