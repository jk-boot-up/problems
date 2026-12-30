# 1689. Partitioning Into Minimum Number Of Deci-Binary Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partitioning-into-minimum-number-of-deci-binary-numbers/)

## Problem

A deci-binary number has only the digits 0 and 1 and no leading zeros. Return the smallest count of such numbers with the sum `n` (given as text).

**Example**
```
"32"    → 3   (10 + 11 + 11)
"82734" → 8
```

**Constraints**
* up to `10^5` digits

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-subtract-the-numbers-really](v1-subtract-the-numbers-really/README.md) | Subtract the numbers really | `O(n)` | `O(n)` | [▶ animation](v1-subtract-the-numbers-really/animation/index.html) |
| [v2-largest-digit](v2-largest-digit/README.md) | Largest digit | `O(n)` | `O(1)` | [▶ animation](v2-largest-digit/animation/index.html) |
