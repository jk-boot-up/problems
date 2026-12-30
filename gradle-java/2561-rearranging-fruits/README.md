# 2561. Rearranging Fruits

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rearranging-fruits/)

## Problem

Both baskets hold `n` fruits. Swapping a fruit from each basket costs the smaller of the two prices. Return the lowest total cost to make both baskets equal (as multisets), or -1.

**Example**
```
[4,2,2,2], [1,4,1,2] → 1
[2,3,4,1], [3,2,5,1] → -1
```

**Constraints**
* `1 <= n <= 10^5`, prices up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-both-baskets](v1-sort-both-baskets/README.md) | Sort both baskets | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-both-baskets/animation/index.html) |
| [v2-count-the-surplus-use-the-cheapest-as-helper](v2-count-the-surplus-use-the-cheapest-as-helper/README.md) | Count the surplus, use the cheapest as helper | `O(n log n)` | `O(n)` | [▶ animation](v2-count-the-surplus-use-the-cheapest-as-helper/animation/index.html) |
