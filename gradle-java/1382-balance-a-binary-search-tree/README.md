# 1382. Balance a Binary Search Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/balance-a-binary-search-tree/)

## Problem

Return a balanced binary search tree with the same values: the depths of the two subtrees of each node differ by at most 1. Any such tree is accepted.

**Example**
```
[1,null,2,null,3,null,4] → for example [2,1,3,null,null,null,4]
[2,1,3]                  → [2,1,3]
```

**Constraints**
* `1` to `10^4` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rotations-only](v1-rotations-only/README.md) | Rotations only | `O(n)` | `O(1)` | [▶ animation](v1-rotations-only/animation/index.html) |
| [v2-rebuild-from-the-sorted-order](v2-rebuild-from-the-sorted-order/README.md) | Rebuild from the sorted order | `O(n)` | `O(n)` | [▶ animation](v2-rebuild-from-the-sorted-order/animation/index.html) |
