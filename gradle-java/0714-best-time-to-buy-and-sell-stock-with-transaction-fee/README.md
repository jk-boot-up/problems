# 714. Best Time to Buy and Sell Stock with Transaction Fee

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)

## Problem

You may trade as many times as you like, holding at most one share, and every sale costs `fee`. Return the maximum profit.

**Example**
```
prices = [1,3,2,8,4,9], fee = 2 → 8   ((8 − 1 − 2) + (9 − 4 − 2))
```

**Constraints**
* `1 <= prices.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-over-sale-days](v1-table-over-sale-days/README.md) | Table over sale days | `O(n²)` | `O(n)` | [▶ animation](v1-table-over-sale-days/animation/index.html) |
| [v2-two-state-machine](v2-two-state-machine/README.md) | Two-state machine | `O(n)` | `O(1)` | [▶ animation](v2-two-state-machine/animation/index.html) |
