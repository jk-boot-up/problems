# 2483. Minimum Penalty for a Shop

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-penalty-for-a-shop/)

## Problem

`customers[i]` is `Y` if customers come in hour `i`, otherwise `N`. If the shop closes at hour `j`, each open hour without customers and each closed hour with customers costs 1. Return the earliest hour with the lowest penalty.

**Example**
```
"YYNY"  → 2
"NNNNN" → 0
"YYYY"  → 4
```

**Constraints**
* `1 <= customers.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-penalty-for-every-hour](v1-penalty-for-every-hour/README.md) | Penalty for every hour | `O(n²)` | `O(1)` | [▶ animation](v1-penalty-for-every-hour/animation/index.html) |
| [v2-running-score](v2-running-score/README.md) | Running score | `O(n)` | `O(1)` | [▶ animation](v2-running-score/animation/index.html) |
