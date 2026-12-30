# 559. Maximum Depth of N-ary Tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-depth-of-n-ary-tree/)

## Problem

Return the maximum depth (number of nodes on the longest root-to-leaf path) of an n-ary tree.

The tree uses `NaryMaxDepth.Node`, which has `val` and `children`.

**Example**
```
1 → (3 → 5, 6), 2, 4   → 3
```

**Constraints**
* `0 <= n <= 10^4`, height at most 1000

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursive-depth](v1-recursive-depth/README.md) | Recursive depth | `O(n)` | `O(h)` | [▶ animation](v1-recursive-depth/animation/index.html) |
| [v2-level-by-level](v2-level-by-level/README.md) | Level by level | `O(n)` | `O(w)` | [▶ animation](v2-level-by-level/animation/index.html) |
