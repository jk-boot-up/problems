# 766. Toeplitz Matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/toeplitz-matrix/)

## Problem

A matrix is Toeplitz if all diagonals from the upper left to the lower right contain equal values. Return whether this is the case.

**Example**
```
[[1,2,3,4],[5,1,2,3],[9,5,1,2]] → true
[[1,2],[2,2]]                   → false
```

**Constraints**
* up to `20 × 20` values

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-value-per-diagonal](v1-one-value-per-diagonal/README.md) | One value per diagonal | `O(m · n)` | `O(m + n)` | [▶ animation](v1-one-value-per-diagonal/animation/index.html) |
| [v2-compare-with-the-upper-left-neighbour](v2-compare-with-the-upper-left-neighbour/README.md) | Compare with the upper left neighbour | `O(m · n)` | `O(1)` | [▶ animation](v2-compare-with-the-upper-left-neighbour/animation/index.html) |
