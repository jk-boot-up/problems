# 1281. Subtract the Product and Sum of Digits of an Integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/)

## Problem

Return the product of the digits of `n` minus their sum.

**Example**
```
234  → 15   (24 − 9)
4421 → 21
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-work-on-the-text](v1-work-on-the-text/README.md) | Work on the text | `O(log n)` | `O(log n)` | [▶ animation](v1-work-on-the-text/animation/index.html) |
| [v2-take-off-digits](v2-take-off-digits/README.md) | Take off digits | `O(log n)` | `O(1)` | [▶ animation](v2-take-off-digits/animation/index.html) |
