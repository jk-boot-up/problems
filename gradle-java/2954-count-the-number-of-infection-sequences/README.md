# 2954. Count the Number of Infection Sequences

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-infection-sequences/)

## Problem

`n` people stand in a line; those at the sorted positions `sick` are infected. In each step, one healthy person next to an infected one is infected. Return the number of different orders, modulo `10^9 + 7`.

**Example**
```
n = 5, sick = [0,4] → 4
n = 4, sick = [1]   → 3
```

**Constraints**
* `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binomials-with-pascal-s-triangle](v1-binomials-with-pascal-s-triangle/README.md) | Binomials with Pascal's triangle | `O(n²)` | `O(n)` | [▶ animation](v1-binomials-with-pascal-s-triangle/animation/index.html) |
| [v2-mix-the-gaps-double-the-inner-ones](v2-mix-the-gaps-double-the-inner-ones/README.md) | Mix the gaps, double the inner ones | `O(n)` | `O(n)` | [▶ animation](v2-mix-the-gaps-double-the-inner-ones/animation/index.html) |
