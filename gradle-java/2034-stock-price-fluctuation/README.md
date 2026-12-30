# 2034. Stock Price Fluctuation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stock-price-fluctuation/)

## Problem

Records `(timestamp, price)` arrive in any order; a later record for the same timestamp corrects the earlier one. Support `update`, `current()` (price at the latest timestamp), `maximum()` and `minimum()`.

**Example**
```
update(1,10), update(2,5), current() → 5, maximum() → 10
update(1,3), maximum() → 5, update(4,2), minimum() → 2
```

**Constraints**
* up to `10^5` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-heaps-with-lazy-removal](v1-two-heaps-with-lazy-removal/README.md) | Two heaps with lazy removal | `O(log n)` | `O(u)` | [▶ animation](v1-two-heaps-with-lazy-removal/animation/index.html) |
| [v2-sorted-map-of-prices-with-counters](v2-sorted-map-of-prices-with-counters/README.md) | Sorted map of prices with counters | `O(log n)` | `O(n)` | [▶ animation](v2-sorted-map-of-prices-with-counters/animation/index.html) |
