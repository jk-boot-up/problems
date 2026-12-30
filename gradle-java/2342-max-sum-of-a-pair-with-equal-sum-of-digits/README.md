# 2342. Max Sum of a Pair With Equal Sum of Digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/)

## Problem

Return the largest `nums[i] + nums[j]` with `i != j` for two numbers with equal digit sums, or `-1`.

**Example**
```
[18,43,36,13,7] → 54   (18 + 36, digit sum 9)
[10,12,19,14]   → -1
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(n)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-largest-number-per-digit-sum](v2-largest-number-per-digit-sum/README.md) | Largest number per digit sum | `O(n · d)` | `O(1)` | [▶ animation](v2-largest-number-per-digit-sum/animation/index.html) |
