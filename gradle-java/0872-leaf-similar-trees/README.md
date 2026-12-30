# 872. Leaf-Similar Trees

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/leaf-similar-trees/)

## Problem

Two binary trees are **leaf-similar** if their leaf values, read left to right, form the same sequence. Return whether `root1` and `root2`
are leaf-similar.

**Example**
```
[3,5,1,6,2,9,8,null,null,7,4] and [3,5,1,6,7,4,2,null,null,null,null,null,null,9,8] → true
[1,2,3] and [1,3,2] → false
```

**Constraints**
* `1 <= nodes <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-leaf-sequences](v1-collect-leaf-sequences/README.md) | Collect leaf sequences | `O(n + m)` | `O(n + m)` | [▶ animation](v1-collect-leaf-sequences/animation/index.html) |
| [v2-compare-leaf-by-leaf](v2-compare-leaf-by-leaf/README.md) | Compare leaf by leaf | `O(n + m)` | `O(h)` | [▶ animation](v2-compare-leaf-by-leaf/animation/index.html) |
