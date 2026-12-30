# 1975. Maximum Matrix Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-matrix-sum/)

## Problem

One operation multiplies two neighbouring numbers of the matrix by `-1`. Return the largest possible sum after any number of operations.

**Example**
```
[[1,-1],[-1,1]]              → 4
[[1,2,3],[-1,-2,-3],[1,2,3]] → 16
```

**Constraints**
* `2 <= n <= 250`, values from `-10^5` to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-best-sums-for-both-parities](v1-best-sums-for-both-parities/README.md) | Best sums for both parities | `O(n²)` | `O(1)` | [▶ animation](v1-best-sums-for-both-parities/animation/index.html) |
| [v2-parity-of-the-negative-numbers](v2-parity-of-the-negative-numbers/README.md) | Parity of the negative numbers | `O(n²)` | `O(1)` | [▶ animation](v2-parity-of-the-negative-numbers/animation/index.html) |
