# 2196. Create Binary Tree From Descriptions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/create-binary-tree-from-descriptions/)

## Problem

Each `descriptions[i] = [parent, child, isLeft]` says that `child` is the left (1) or right (0) child of `parent`. All values are unique. Build the binary tree and return its root.

**Example**
```
[[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]] → [50,20,80,15,17,19]
[[1,2,1],[2,3,0],[3,4,1]]                           → [1,2,null,null,3,4]
```

**Constraints**
* up to `10^4` descriptions

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-find-the-root-then-search-the-children](v1-find-the-root-then-search-the-children/README.md) | Find the root, then search the children | `O(n²)` | `O(n)` | [▶ animation](v1-find-the-root-then-search-the-children/animation/index.html) |
| [v2-map-from-value-to-node](v2-map-from-value-to-node/README.md) | Map from value to node | `O(n)` | `O(n)` | [▶ animation](v2-map-from-value-to-node/animation/index.html) |
