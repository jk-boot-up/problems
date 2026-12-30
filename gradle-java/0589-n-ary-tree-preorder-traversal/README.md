# 589. N-ary Tree Preorder Traversal

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-ary-tree-preorder-traversal/)

## Problem

Return the preorder traversal (node, then its children left to right) of an n-ary tree.

The tree uses `NaryPreorder.Node`, which has `val` and `children`.

**Example**
```
1
├─ 3
│  ├─ 5
│  └─ 6
├─ 2
└─ 4                → [1,3,5,6,2,4]
```

**Constraints**
* `0 <= n <= 10^4`, height at most 1000

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(n)` | `O(h)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-iterative-with-a-stack](v2-iterative-with-a-stack/README.md) | Iterative with a stack | `O(n)` | `O(n)` | [▶ animation](v2-iterative-with-a-stack/animation/index.html) |
