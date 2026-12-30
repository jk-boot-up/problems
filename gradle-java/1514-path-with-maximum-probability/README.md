# 1514. Path with Maximum Probability

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-with-maximum-probability/)

## Problem

An undirected graph has `n` nodes; edge `edges[i]` succeeds with probability `succProb[i]`. Return the highest probability of a path from
`start` to `end` (the product of its edges), or 0 if there is none.

**Example**
```
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2 → 0.25
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.3], start = 0, end = 2 → 0.3
```

**Constraints**
* `2 <= n <= 10^4`, up to `2 * 10^4` edges, `0 <= succProb[i] <= 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-repeated-passes-over-the-edges](v1-repeated-passes-over-the-edges/README.md) | Repeated passes over the edges | `O(V · E)` | `O(V)` | [▶ animation](v1-repeated-passes-over-the-edges/animation/index.html) |
| [v2-dijkstra-with-a-max-heap](v2-dijkstra-with-a-max-heap/README.md) | Dijkstra with a max-heap | `O((V + E) log V)` | `O(V + E)` | [▶ animation](v2-dijkstra-with-a-max-heap/animation/index.html) |
