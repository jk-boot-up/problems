# 404. Sum of Left Leaves

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-left-leaves/)

## Problem

Return the sum of all **left leaves**: leaves that are the left child of their parent.

**Example**
```
[3,9,20,null,null,15,7] → 24   (9 + 15)
[1]                     → 0
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dfs-with-an-is-left-flag](v1-dfs-with-an-is-left-flag/README.md) | DFS with an is-left flag | `O(n)` | `O(h)` | [▶ animation](v1-dfs-with-an-is-left-flag/animation/index.html) |
| [v2-stack-of-nodes](v2-stack-of-nodes/README.md) | Stack of nodes | `O(n)` | `O(h)` | [▶ animation](v2-stack-of-nodes/animation/index.html) |
