# 2946. Matrix Similarity After Cyclic Shifts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/matrix-similarity-after-cyclic-shifts/)

## Problem

In each of `k` steps, every row with an even index is shifted cyclically to the left by one, every row with an odd index to the right. Return whether the matrix equals the original after all steps.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]], k = 4       → false
[[1,2,1,2],[5,5,5,5],[6,3,6,3]], k = 2 → true
```

**Constraints**
* up to `25 × 25` numbers, `1 <= k <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-all-steps](v1-simulate-all-steps/README.md) | Simulate all steps | `O(k · m · n)` | `O(n)` | [▶ animation](v1-simulate-all-steps/animation/index.html) |
| [v2-compare-with-the-shifted-index](v2-compare-with-the-shifted-index/README.md) | Compare with the shifted index | `O(m · n)` | `O(1)` | [▶ animation](v2-compare-with-the-shifted-index/animation/index.html) |
