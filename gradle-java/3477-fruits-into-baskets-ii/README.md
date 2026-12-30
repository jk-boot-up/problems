# 3477. Fruits Into Baskets II

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Segment Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fruits-into-baskets-ii/)

## Problem

Each fruit type is placed from left to right into the leftmost free basket with at least its quantity; each basket holds only one type. Return how many types remain without a basket.

**Example**
```
fruits = [4,2,5], baskets = [3,5,4] → 1
fruits = [3,6,1], baskets = [6,4,7] → 0
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-each-basket](v1-look-at-each-basket/README.md) | Look at each basket | `O(n²)` | `O(n)` | [▶ animation](v1-look-at-each-basket/animation/index.html) |
| [v2-leftmost-basket-that-is-large-enough](v2-leftmost-basket-that-is-large-enough/README.md) | Leftmost basket that is large enough | `O(n log n)` | `O(n)` | [▶ animation](v2-leftmost-basket-that-is-large-enough/animation/index.html) |
