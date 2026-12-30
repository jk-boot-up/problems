# 1791. Find Center of Star Graph

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-center-of-star-graph/)

## Problem

An undirected **star** graph has one centre connected to every other node, and no other edges. Given its edges, return the centre.

**Example**
```
[[1,2],[2,3],[4,2]]       → 2
[[1,2],[5,1],[1,3],[1,4]] → 1
```

**Constraints**
* `3 <= n <= 10^5`; the input is a valid star

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-edges-of-each-node](v1-count-the-edges-of-each-node/README.md) | Count the edges of each node | `O(n)` | `O(n)` | [▶ animation](v1-count-the-edges-of-each-node/animation/index.html) |
| [v2-compare-two-edges](v2-compare-two-edges/README.md) | Compare two edges | `O(1)` | `O(1)` | [▶ animation](v2-compare-two-edges/animation/index.html) |
