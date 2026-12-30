# 778. Swim in Rising Water

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/swim-in-rising-water/)

## Problem

`grid[i][j]` is the elevation of a cell in an `n × n` grid. At time `t` the water level is `t`, and you can swim between adjacent cells whose
elevations are both at most `t`. Return the least time to go from the top-left to the bottom-right.

**Example**
```
[[0,2],[1,3]] → 3
```

**Constraints**
* `1 <= n <= 50`; values are a permutation of `0 .. n²-1`.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-water-level](v1-try-every-water-level/README.md) | Try every water level | `O(n⁴)` | `O(n²)` | [▶ animation](v1-try-every-water-level/animation/index.html) |
| [v2-join-cells-as-the-water-rises](v2-join-cells-as-the-water-rises/README.md) | Join cells as the water rises | `O(n² · α(n))` | `O(n²)` | [▶ animation](v2-join-cells-as-the-water-rises/animation/index.html) |
| [v3-min-heap-on-path-maximum](v3-min-heap-on-path-maximum/README.md) | Min-heap on path maximum | `O(n² log n)` | `O(n²)` | [▶ animation](v3-min-heap-on-path-maximum/animation/index.html) |
