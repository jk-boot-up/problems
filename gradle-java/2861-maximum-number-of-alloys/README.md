# 2861. Maximum Number of Alloys

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-alloys/)

## Problem

Machine `i` needs `composition[i][j]` units of metal `j` per alloy. `stock[j]` units are available, more cost `cost[j]` each. All alloys must come from a single machine. Return the largest number for a total price of at most `budget`.

**Example**
```
composition = [[1,1,1],[1,1,10]], stock = [0,0,0], cost = [1,2,3], budget = 15   → 2
composition = [[1,1,1],[1,1,10]], stock = [0,0,100], cost = [1,2,3], budget = 15 → 5
```

**Constraints**
* `1 <= n, k <= 100`, `budget, stock[j] <= 10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-use-up-the-stock-then-divide](v1-use-up-the-stock-then-divide/README.md) | Use up the stock, then divide | `O(k · n log n)` | `O(n)` | [▶ animation](v1-use-up-the-stock-then-divide/animation/index.html) |
| [v2-search-the-number-per-machine](v2-search-the-number-per-machine/README.md) | Search the number per machine | `O(k · n · log V)` | `O(1)` | [▶ animation](v2-search-the-number-per-machine/animation/index.html) |
