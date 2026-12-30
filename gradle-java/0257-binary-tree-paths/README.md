# 257. Binary Tree Paths

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-paths/)

## Problem

Return all root-to-leaf paths of a binary tree, in any order, written as `"a->b->c"`.

**Example**
```
[1,2,3,null,5] → ["1->2->5","1->3"]
[1]            → ["1"]
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-with-texts](v1-stack-with-texts/README.md) | Stack with texts | `O(n · h)` | `O(n · h)` | [▶ animation](v1-stack-with-texts/animation/index.html) |
| [v2-dfs-carrying-the-path](v2-dfs-carrying-the-path/README.md) | DFS carrying the path | `O(n · h)` | `O(h)` | [▶ animation](v2-dfs-carrying-the-path/animation/index.html) |
