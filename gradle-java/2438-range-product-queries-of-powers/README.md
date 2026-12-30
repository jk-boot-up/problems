# 2438. Range Product Queries of Powers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-product-queries-of-powers/)

## Problem

`powers` is the sorted array of the fewest powers of 2 that sum to `n`. For every query `[l, r]`, return `powers[l] · … · powers[r]` modulo `10^9 + 7`.

**Example**
```
n = 15, queries = [[0,1],[2,2],[0,3]] → [2,4,64]
n = 2, queries = [[0,0]]              → [2]
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^5` queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-multiply-the-range](v1-multiply-the-range/README.md) | Multiply the range | `O(q log n)` | `O(1)` | [▶ animation](v1-multiply-the-range/animation/index.html) |
| [v2-add-the-exponents](v2-add-the-exponents/README.md) | Add the exponents | `O(log n + q)` | `O(1)` | [▶ animation](v2-add-the-exponents/animation/index.html) |
