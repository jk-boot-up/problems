# 1169. Invalid Transactions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/invalid-transactions/)

## Problem

A transaction `"name,time,amount,city"` is possibly invalid if its amount is over 1000, or if the same name has a transaction in another city at most 60 minutes away. Return all possibly invalid ones in any order.

**Example**
```
["alice,20,800,mtv","alice,50,100,beijing"] → both
["alice,20,800,mtv","alice,50,1200,mtv"]    → ["alice,50,1200,mtv"]
```

**Constraints**
* up to `1000` transactions

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(n)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-window-of-60-minutes-per-name](v2-window-of-60-minutes-per-name/README.md) | Window of 60 minutes per name | `O(n log n)` | `O(n)` | [▶ animation](v2-window-of-60-minutes-per-name/animation/index.html) |
