# 1833. Maximum Ice Cream Bars

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-ice-cream-bars/)

## Problem

`costs[i]` is the price of a bar. Return the largest number of bars that can be bought with `coins` coins.

**Example**
```
[1,3,2,4,1], coins = 7    → 4
[10,6,8,7,7,8], coins = 5 → 0
[1,6,3,1,2,5], coins = 20 → 6
```

**Constraints**
* `1 <= costs.length, costs[i] <= 10^5`, `1 <= coins <= 10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-prices](v1-sort-the-prices/README.md) | Sort the prices | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-prices/animation/index.html) |
| [v2-counting-sort](v2-counting-sort/README.md) | Counting sort | `O(n + P)` | `O(P)` | [▶ animation](v2-counting-sort/animation/index.html) |
