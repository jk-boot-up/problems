# 889. Construct Binary Tree from Preorder and Postorder Traversal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)

## Problem

All values are different. Build a binary tree from its `preorder` and `postorder` traversal. If several trees are possible, any of them is accepted.

**Example**
```
[1,2,4,5,3,6,7], [4,5,2,6,7,3,1] → [1,2,3,4,5,6,7]
```

**Constraints**
* `1 <= n <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-each-time](v1-search-each-time/README.md) | Search each time | `O(n²)` | `O(n²)` | [▶ animation](v1-search-each-time/animation/index.html) |
| [v2-map-of-positions](v2-map-of-positions/README.md) | Map of positions | `O(n)` | `O(n)` | [▶ animation](v2-map-of-positions/animation/index.html) |
