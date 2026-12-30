# 1711. Count Good Meals

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-meals/)

## Problem

Two different items form a good meal if the sum of their values is a power of two. Return the number of good meals modulo `10^9 + 7`; items with equal values count separately.

**Example**
```
[1,3,5,7,9]     → 4
[1,1,1,3,3,3,7] → 15
```

**Constraints**
* `1 <= n <= 10^5`, values from `0` to `2^20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-look-up-every-power-of-two](v2-look-up-every-power-of-two/README.md) | Look up every power of two | `O(22 · n)` | `O(n)` | [▶ animation](v2-look-up-every-power-of-two/animation/index.html) |
