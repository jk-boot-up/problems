# 188. Best Time to Buy and Sell Stock IV

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/)

## Problem

You may complete **at most `k`** transactions (buy then sell, never holding two shares). Return the maximum profit.

**Example**
```
k = 2, prices = [2,4,1]         → 2
k = 2, prices = [3,2,6,5,0,3]   → 7
```

**Constraints**
* `1 <= k <= 100`; `1 <= prices.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-of-trades-and-days](v1-table-of-trades-and-days/README.md) | Table of trades and days | `O(n · k)` | `O(n · k)` | [▶ animation](v1-table-of-trades-and-days/animation/index.html) |
| [v2-k-state-machine](v2-k-state-machine/README.md) | k-state machine | `O(n·k)` | `O(k)` | [▶ animation](v2-k-state-machine/animation/index.html) |
