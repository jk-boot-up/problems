# 1305. All Elements in Two Binary Search Trees

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/)

## Problem

Return all values from two BSTs in one ascending list.

**Example**
```
root1 = [2,1,4], root2 = [1,0,3]   → [0,1,1,2,3,4]
root1 = [1,null,8], root2 = [8,1]  → [1,1,8,8]
```

**Constraints**
* `0 <= nodes per tree <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-and-sort](v1-collect-and-sort/README.md) | Collect and sort | `O(n log n)` | `O(n)` | [▶ animation](v1-collect-and-sort/animation/index.html) |
| [v2-in-order-lists-then-merge](v2-in-order-lists-then-merge/README.md) | In-order lists, then merge | `O(m + n)` | `O(m + n)` | [▶ animation](v2-in-order-lists-then-merge/animation/index.html) |
