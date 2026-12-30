# 1162. As Far from Land as Possible

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/as-far-from-land-as-possible/)

## Problem

In an `n × n` grid of `0` (water) and `1` (land), find a water cell whose Manhattan distance to the nearest land is as large as possible,
and return that distance. Return `-1` if there is no land or no water.

**Example**
```
[[1,0,1],[0,0,0],[1,0,1]] → 2
[[1,0,0],[0,0,0],[0,0,0]] → 4
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-all-land-cells](v1-compare-with-all-land-cells/README.md) | Compare with all land cells | `O(n⁴)` | `O(n²)` | [▶ animation](v1-compare-with-all-land-cells/animation/index.html) |
| [v2-multi-source-bfs](v2-multi-source-bfs/README.md) | Multi-source BFS | `O(n²)` | `O(n²)` | [▶ animation](v2-multi-source-bfs/animation/index.html) |
| [v3-two-passes-over-the-grid](v3-two-passes-over-the-grid/README.md) | Two passes over the grid | `O(n²)` | `O(n²)` | [▶ animation](v3-two-passes-over-the-grid/animation/index.html) |
