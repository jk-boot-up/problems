# 51. N-Queens

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-queens/)

## Problem

Return all distinct solutions to the `n`-queens puzzle as boards of strings, where `'Q'` is a queen and `'.'` an empty square.

**Example**
```
n = 4 → [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
```

**Constraints**
* `1 <= n <= 9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-orders-of-columns](v1-test-all-orders-of-columns/README.md) | Test all orders of columns | `O(n! · n²)` | `O(n)` | [▶ animation](v1-test-all-orders-of-columns/animation/index.html) |
| [v2-backtracking-with-attack-sets](v2-backtracking-with-attack-sets/README.md) | Backtracking with attack sets | `O(n!)` | `O(n)` | [▶ animation](v2-backtracking-with-attack-sets/animation/index.html) |
