# 103. Binary Tree Zigzag Level Order Traversal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)

## Problem

Return the zigzag level-order traversal: the first level left to right, the next right to left, and so on.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[20,9],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-normal-levels-then-reverse](v1-normal-levels-then-reverse/README.md) | Normal levels, then reverse | `O(n)` | `O(n)` | [▶ animation](v1-normal-levels-then-reverse/animation/index.html) |
| [v2-bfs-with-alternating-direction](v2-bfs-with-alternating-direction/README.md) | BFS with alternating direction | `O(n)` | `O(w)` | [▶ animation](v2-bfs-with-alternating-direction/animation/index.html) |
