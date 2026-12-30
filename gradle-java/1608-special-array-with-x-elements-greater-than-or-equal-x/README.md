# 1608. Special Array With X Elements Greater Than or Equal X

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/)

## Problem

Return the number `x` for which exactly `x` numbers of the array are greater than or equal to `x`, or `-1`. There is at most one such `x`.

**Example**
```
[3,5]       → 2
[0,0]       → -1
[0,4,3,0,4] → 3
```

**Constraints**
* `1 <= n <= 100`, values up to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-each-x](v1-try-each-x/README.md) | Try each x | `O(n²)` | `O(1)` | [▶ animation](v1-try-each-x/animation/index.html) |
| [v2-sort-and-compare](v2-sort-and-compare/README.md) | Sort and compare | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-compare/animation/index.html) |
| [v3-count-from-the-right](v3-count-from-the-right/README.md) | Count from the right | `O(n)` | `O(n)` | [▶ animation](v3-count-from-the-right/animation/index.html) |
