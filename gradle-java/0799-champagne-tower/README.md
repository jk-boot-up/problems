# 799. Champagne Tower

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/champagne-tower/)

## Problem

Glasses form a pyramid with `i + 1` glasses in row `i`. `poured` cups are poured into the top glass; what a full glass cannot hold flows in equal parts to the two glasses below. Return how full glass `query_glass` in row `query_row` is.

**Example**
```
poured = 1, row 1, glass 1 → 0.0
poured = 2, row 1, glass 1 → 0.5
poured = 100000009, row 33, glass 17 → 1.0
```

**Constraints**
* `0 <= poured <= 10^9`, `query_row < 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-ask-the-glasses-above](v1-ask-the-glasses-above/README.md) | Ask the glasses above | `O(r²)` | `O(r²)` | [▶ animation](v1-ask-the-glasses-above/animation/index.html) |
| [v2-pour-row-by-row](v2-pour-row-by-row/README.md) | Pour row by row | `O(r²)` | `O(r)` | [▶ animation](v2-pour-row-by-row/animation/index.html) |
