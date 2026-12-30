# 1052. Grumpy Bookstore Owner

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/grumpy-bookstore-owner/)

## Problem

In minute `i`, `customers[i]` people visit. They are unsatisfied if `grumpy[i] == 1`. Once, the owner can stay calm for `minutes` consecutive minutes. Return the largest number of satisfied customers.

**Example**
```
customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3 → 16
customers = [1], grumpy = [0], minutes = 1                             → 1
```

**Constraints**
* `1 <= minutes <= n <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-window](v1-try-every-window/README.md) | Try every window | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-window/animation/index.html) |
| [v2-slide-over-the-lost-customers](v2-slide-over-the-lost-customers/README.md) | Slide over the lost customers | `O(n)` | `O(1)` | [▶ animation](v2-slide-over-the-lost-customers/animation/index.html) |
