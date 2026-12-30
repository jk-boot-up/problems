# 2918. Minimum Equal Sum of Two Arrays After Replacing Zeros

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/)

## Problem

Replace every 0 in both arrays by a positive integer so that both have the same sum. Return the smallest possible sum or -1.

**Example**
```
[3,2,0,1,0] and [6,5,0] → 12
[2,0,2,0] and [1,4]     → -1
```

**Constraints**
* up to `10^5` elements, values up to `10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-really-fill-in-the-numbers](v1-really-fill-in-the-numbers/README.md) | Really fill in the numbers | `O(n + m)` | `O(n + m)` | [▶ animation](v1-really-fill-in-the-numbers/animation/index.html) |
| [v2-compare-the-smallest-sums](v2-compare-the-smallest-sums/README.md) | Compare the smallest sums | `O(n + m)` | `O(1)` | [▶ animation](v2-compare-the-smallest-sums/animation/index.html) |
