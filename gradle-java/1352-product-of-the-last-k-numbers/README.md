# 1352. Product of the Last K Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/product-of-the-last-k-numbers/)

## Problem

`add(num)` appends a number to a stream. `getProduct(k)` returns the product of the last `k` numbers.

**Example**
```
add 3, 0, 2, 5, 4: getProduct(2) → 20, getProduct(3) → 40, getProduct(4) → 0
add 8:             getProduct(2) → 32
```

**Constraints**
* `0 <= num <= 100`, up to `4 * 10^4` calls, products fit in an `int`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-multiply-on-demand](v1-multiply-on-demand/README.md) | Multiply on demand | `O(k)` | `O(n)` | [▶ animation](v1-multiply-on-demand/animation/index.html) |
| [v2-prefix-products-that-restart-at-0](v2-prefix-products-that-restart-at-0/README.md) | Prefix products that restart at 0 | `O(1)` | `O(n)` | [▶ animation](v2-prefix-products-that-restart-at-0/animation/index.html) |
