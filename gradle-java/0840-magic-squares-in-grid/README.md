# 840. Magic Squares In Grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/magic-squares-in-grid/)

## Problem

A 3 × 3 magic square contains the numbers 1 to 9 once each, and all rows, columns and both diagonals have the same sum. Return how many 3 × 3 parts of the grid are magic squares. The grid can also contain other numbers from 0 to 15.

**Example**
```
[[4,3,8,4],[9,5,1,9],[2,7,6,2]] → 1
[[8]]                           → 0
```

**Constraints**
* up to `10 × 10` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-the-definition](v1-check-the-definition/README.md) | Check the definition | `O(m · n)` | `O(1)` | [▶ animation](v1-check-the-definition/animation/index.html) |
| [v2-known-ring-around-the-5](v2-known-ring-around-the-5/README.md) | Known ring around the 5 | `O(m · n)` | `O(1)` | [▶ animation](v2-known-ring-around-the-5/animation/index.html) |
