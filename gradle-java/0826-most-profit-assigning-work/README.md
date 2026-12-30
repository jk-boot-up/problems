# 826. Most Profit Assigning Work

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-profit-assigning-work/)

## Problem

Job `i` has `difficulty[i]` and `profit[i]`. A worker can do one job whose difficulty is at most their ability `worker[j]`; the same job can be done by several workers. Return the largest total profit.

**Example**
```
difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7] → 100
difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]        → 0
```

**Constraints**
* up to `10^4` jobs and workers, values up to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-jobs-and-workers](v1-sort-jobs-and-workers/README.md) | Sort jobs and workers | `O(n log n + m log m)` | `O(n + m)` | [▶ animation](v1-sort-jobs-and-workers/animation/index.html) |
| [v2-best-profit-for-each-ability](v2-best-profit-for-each-ability/README.md) | Best profit for each ability | `O(n + m + V)` | `O(V)` | [▶ animation](v2-best-profit-for-each-ability/animation/index.html) |
