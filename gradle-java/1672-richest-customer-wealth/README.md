# 1672. Richest Customer Wealth

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/richest-customer-wealth/)

## Problem

`accounts[i][j]` is the money customer `i` has in bank `j`. Return the wealth (row total) of the richest customer.

**Example**
```
[[1,2,3],[3,2,1]]      → 6
[[1,5],[7,3],[3,5]]    → 10
```

**Constraints**
* `1 <= m, n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-store-all-totals](v1-store-all-totals/README.md) | Store all totals | `O(m · n)` | `O(m)` | [▶ animation](v1-store-all-totals/animation/index.html) |
| [v2-row-sums](v2-row-sums/README.md) | Row sums | `O(mn)` | `O(1)` | [▶ animation](v2-row-sums/animation/index.html) |
