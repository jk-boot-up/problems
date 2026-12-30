# 310. Minimum Height Trees

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-height-trees/)

## Problem

A tree with `n` nodes can be rooted at any node. Return all roots that give the smallest height.

**Example**
```
n = 4, [[1,0],[1,2],[1,3]]             → [1]
n = 6, [[3,0],[3,1],[3,2],[3,4],[5,4]] → [3,4]
```

**Constraints**
* `1 <= n <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-measure-every-root](v1-measure-every-root/README.md) | Measure every root | `O(n²)` | `O(n)` | [▶ animation](v1-measure-every-root/animation/index.html) |
| [v2-peel-leaves-to-the-centre](v2-peel-leaves-to-the-centre/README.md) | Peel leaves to the centre | `O(n)` | `O(n)` | [▶ animation](v2-peel-leaves-to-the-centre/animation/index.html) |
