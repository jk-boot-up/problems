# 2467. Most Profitable Path in a Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-profitable-path-in-a-tree/)

## Problem

Alice starts at node 0 and goes to some leaf, Bob starts at `bob` and goes to node 0, one edge per second each. Whoever opens the gate of a node first gets `amount` (or pays it, if negative); if both arrive together, they share it. Return Alice's highest possible income.

**Example**
```
edges = [[0,1],[1,2],[1,3],[3,4]], bob = 3, amount = [-2,4,2,-4,6] → 6
edges = [[0,1]], bob = 1, amount = [-7280,2350]                    → -7280
```

**Constraints**
* `2 <= n <= 10^5`, all amounts are even

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-follow-each-leaf-upwards](v1-follow-each-leaf-upwards/README.md) | Follow each leaf upwards | `O(n · h)` | `O(n)` | [▶ animation](v1-follow-each-leaf-upwards/animation/index.html) |
| [v2-change-bob-s-nodes-first](v2-change-bob-s-nodes-first/README.md) | Change Bob's nodes first | `O(n)` | `O(n)` | [▶ animation](v2-change-bob-s-nodes-first/animation/index.html) |
