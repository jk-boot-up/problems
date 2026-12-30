# 1648. Sell Diminishing-Valued Colored Balls

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sell-diminishing-valued-colored-balls/)

## Problem

A ball of a colour is worth the number of balls of that colour still in stock. Return the largest total for selling `orders` balls, modulo `10^9 + 7`.

**Example**
```
inventory = [2,5], orders = 4 → 14   (5 + 4 + 3 + 2)
inventory = [3,5], orders = 6 → 19   (5 + 4 + 3 + 3 + 2 + 2)
```

**Constraints**
* `1 <= inventory.length <= 10^5`, `orders <= min(sum, 10^9)`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sell-one-ball-at-a-time](v1-sell-one-ball-at-a-time/README.md) | Sell one ball at a time | `O(k log n)` | `O(n)` | [▶ animation](v1-sell-one-ball-at-a-time/animation/index.html) |
| [v2-binary-search-on-the-last-price](v2-binary-search-on-the-last-price/README.md) | Binary search on the last price | `O(n log V)` | `O(1)` | [▶ animation](v2-binary-search-on-the-last-price/animation/index.html) |
| [v3-lower-the-highest-level](v3-lower-the-highest-level/README.md) | Lower the highest level | `O(n log n)` | `O(1)` | [▶ animation](v3-lower-the-highest-level/animation/index.html) |
