# 1502. Can Make Arithmetic Progression From Sequence

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/)

## Problem

Return whether the numbers can be reordered so that all neighbours have the same difference.

**Example**
```
[3,5,1] → true
[1,2,4] → false
```

**Constraints**
* `2 <= arr.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-compare](v1-sort-and-compare/README.md) | Sort and compare | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-compare/animation/index.html) |
| [v2-put-each-number-at-its-place](v2-put-each-number-at-its-place/README.md) | Put each number at its place | `O(n)` | `O(1)` | [▶ animation](v2-put-each-number-at-its-place/animation/index.html) |
