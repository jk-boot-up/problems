# 638. Shopping Offers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shopping-offers/)

## Problem

`price[i]` is the price of one piece of item `i`. An offer contains numbers of pieces and, as its last entry, a price; it can be used any number of times. Buy exactly `needs` and return the lowest price.

**Example**
```
price = [2,5], special = [[3,0,5],[1,2,10]], needs = [3,2]               → 14
price = [2,3,4], special = [[1,1,0,4],[2,2,1,9]], needs = [1,2,1]        → 11
```

**Constraints**
* up to `6` items with needs up to `10`, up to `100` offers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-offers-one-after-another](v1-offers-one-after-another/README.md) | Offers one after another | `O(k)` | `O(n · d)` | [▶ animation](v1-offers-one-after-another/animation/index.html) |
| [v2-memoize-the-remaining-needs](v2-memoize-the-remaining-needs/README.md) | Memoize the remaining needs | `O(11^n · s · n)` | `O(11^n)` | [▶ animation](v2-memoize-the-remaining-needs/animation/index.html) |
