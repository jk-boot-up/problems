# 235. Lowest Common Ancestor of a Binary Search Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)

## Problem

Given a BST and two of its nodes `p` and `q`, return their lowest common ancestor (a node is a descendant of itself).

**Example**
```
root = [6,2,8,0,4,7,9,null,null,3,5]: p = 2, q = 8 → 6;  p = 2, q = 4 → 2
```

**Constraints**
* `2 <= n <= 10^5`; values are unique; `p` and `q` exist.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-both-paths](v1-compare-both-paths/README.md) | Compare both paths | `O(h)` | `O(h)` | [▶ animation](v1-compare-both-paths/animation/index.html) |
| [v2-walk-down-by-value](v2-walk-down-by-value/README.md) | Walk down by value | `O(h)` | `O(1)` | [▶ animation](v2-walk-down-by-value/animation/index.html) |
