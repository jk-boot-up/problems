# 1192. Critical Connections in a Network

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/critical-connections-in-a-network/)

## Problem

`n` servers form a connected network. A connection is critical if removing it cuts some server off from another. Return all critical connections in any order.

**Example**
```
n = 4, [[0,1],[1,2],[2,0],[1,3]] → [[1,3]]
n = 2, [[0,1]]                   → [[0,1]]
```

**Constraints**
* `2 <= n <= 10^5`, up to `10^5` connections

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-each-connection](v1-remove-each-connection/README.md) | Remove each connection | `O(e · (n + e))` | `O(n + e)` | [▶ animation](v1-remove-each-connection/animation/index.html) |
| [v2-tarjan-s-bridges](v2-tarjan-s-bridges/README.md) | Tarjan's bridges | `O(n + e)` | `O(n + e)` | [▶ animation](v2-tarjan-s-bridges/animation/index.html) |
