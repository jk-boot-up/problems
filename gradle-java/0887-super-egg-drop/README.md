# 887. Super Egg Drop

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/super-egg-drop/)

## Problem

With `k` eggs, find the highest floor (from 0 to `n`) from which an egg survives a fall. Broken eggs are lost, others can be reused. Return the fewest moves that are sufficient in every case.

**Example**
```
k = 1, n = 2  → 2
k = 2, n = 6  → 3
k = 3, n = 14 → 4
```

**Constraints**
* `1 <= k <= 100`, `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-moves-for-each-number-of-floors](v1-moves-for-each-number-of-floors/README.md) | Moves for each number of floors | `O(k · n · log n)` | `O(n)` | [▶ animation](v1-moves-for-each-number-of-floors/animation/index.html) |
| [v2-floors-that-m-moves-can-cover](v2-floors-that-m-moves-can-cover/README.md) | Floors that m moves can cover | `O(k · m)` | `O(k)` | [▶ animation](v2-floors-that-m-moves-can-cover/animation/index.html) |
