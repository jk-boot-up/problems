# 979. Distribute Coins in Binary Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-coins-in-binary-tree/)

## Problem

A binary tree has `n` nodes and `n` coins in total (`node.val` coins on each node). One move sends one coin across one edge. Return the
fewest moves so that every node has exactly one coin.

**Example**
```
[3,0,0] → 2
[0,3,0] → 3
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compute-each-subtree-again](v1-compute-each-subtree-again/README.md) | Compute each subtree again | `O(n · h)` | `O(h)` | [▶ animation](v1-compute-each-subtree-again/animation/index.html) |
| [v2-post-order-surplus](v2-post-order-surplus/README.md) | Post-order surplus | `O(n)` | `O(h)` | [▶ animation](v2-post-order-surplus/animation/index.html) |
