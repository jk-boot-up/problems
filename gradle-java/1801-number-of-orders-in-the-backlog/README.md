# 1801. Number of Orders in the Backlog

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-orders-in-the-backlog/)

## Problem

`orders[i] = [price, amount, type]` stands for `amount` orders, type 0 to buy, type 1 to sell. A buy order is matched with the cheapest sell order in the backlog if that costs at most its price; a sell order with the highest buy order that pays at least its price. Unmatched orders join the backlog. Return their number at the end, modulo `10^9 + 7`.

**Example**
```
[[10,5,0],[15,2,1],[25,1,1],[30,4,0]] → 6
```

**Constraints**
* up to `10^5` entries, prices and amounts up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-a-list](v1-search-a-list/README.md) | Search a list | `O(n²)` | `O(n)` | [▶ animation](v1-search-a-list/animation/index.html) |
| [v2-two-heaps](v2-two-heaps/README.md) | Two heaps | `O(n log n)` | `O(n)` | [▶ animation](v2-two-heaps/animation/index.html) |
