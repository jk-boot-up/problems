# 2360. Longest Cycle in a Graph

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-cycle-in-a-graph/)

## Problem

In a directed graph each node has at most one outgoing edge: to `edges[i]`, or none if it is -1. Return the length of the longest cycle, or -1 if there is none.

**Example**
```
[3,3,4,2,3] → 3
[2,-1,3,1]  → -1
```

**Constraints**
* `2 <= n <= 10^5`, `edges[i] != i`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-peel-off-nodes-without-incoming-edges](v1-peel-off-nodes-without-incoming-edges/README.md) | Peel off nodes without incoming edges | `O(n)` | `O(n)` | [▶ animation](v1-peel-off-nodes-without-incoming-edges/animation/index.html) |
| [v2-time-stamps](v2-time-stamps/README.md) | Time stamps | `O(n)` | `O(n)` | [▶ animation](v2-time-stamps/animation/index.html) |
