# 869. Reordered Power of 2

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reordered-power-of-2/)

## Problem

Return whether the digits of `n` can be reordered, without a leading zero, to a power of two.

**Example**
```
n = 1  → true
n = 10 → false
```

**Constraints**
* `1 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-orders](v1-try-all-orders/README.md) | Try all orders | `O(d! · d)` | `O(d)` | [▶ animation](v1-try-all-orders/animation/index.html) |
| [v2-compare-digit-counts](v2-compare-digit-counts/README.md) | Compare digit counts | `O(log² n)` | `O(1)` | [▶ animation](v2-compare-digit-counts/animation/index.html) |
