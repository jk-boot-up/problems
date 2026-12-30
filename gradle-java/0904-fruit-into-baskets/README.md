# 904. Fruit Into Baskets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fruit-into-baskets/)

## Problem

`fruits[i]` is the type of tree `i`. Starting at any tree, you move right and must pick one fruit from every tree, but you have only two baskets, each for a single type. Return the most
fruits you can pick.

**Example**
```
[1,2,1]      → 3
[0,1,2,2]    → 3
[1,2,3,2,2]  → 4
```

**Constraints**
* `1 <= fruits.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-start-at-every-tree](v1-start-at-every-tree/README.md) | Start at every tree | `O(n²)` | `O(1)` | [▶ animation](v1-start-at-every-tree/animation/index.html) |
| [v2-window-with-two-types](v2-window-with-two-types/README.md) | Window with two types | `O(n)` | `O(1)` | [▶ animation](v2-window-with-two-types/animation/index.html) |
