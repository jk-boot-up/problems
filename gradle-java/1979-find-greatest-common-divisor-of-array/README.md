# 1979. Find Greatest Common Divisor of Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-greatest-common-divisor-of-array/)

## Problem

Return the greatest common divisor of the smallest and the largest number of the array.

**Example**
```
[2,5,6,9,10] → 2
[7,5,6,8,3]  → 1
[3,3]        → 3
```

**Constraints**
* up to `1000` numbers up to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-down](v1-count-down/README.md) | Count down | `O(n + V)` | `O(1)` | [▶ animation](v1-count-down/animation/index.html) |
| [v2-euclid-with-minimum-and-maximum](v2-euclid-with-minimum-and-maximum/README.md) | Euclid with minimum and maximum | `O(n + log V)` | `O(1)` | [▶ animation](v2-euclid-with-minimum-and-maximum/animation/index.html) |
