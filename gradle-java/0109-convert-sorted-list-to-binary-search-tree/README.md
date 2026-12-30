# 109. Convert Sorted List to Binary Search Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/)

## Problem

Convert a sorted singly linked list into a height-balanced BST.

**Example**
```
-10 → -3 → 0 → 5 → 9  →  [0,-3,9,-10,null,5]  (one valid answer)
```

**Constraints**
* `0 <= n <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-find-the-middle-each-time](v1-find-the-middle-each-time/README.md) | Find the middle each time | `O(n log n)` | `O(log n)` | [▶ animation](v1-find-the-middle-each-time/animation/index.html) |
| [v2-copy-the-values-first](v2-copy-the-values-first/README.md) | Copy the values first | `O(n)` | `O(n)` | [▶ animation](v2-copy-the-values-first/animation/index.html) |
| [v3-in-order-simulation](v3-in-order-simulation/README.md) | In-order simulation | `O(n)` | `O(log n)` | [▶ animation](v3-in-order-simulation/animation/index.html) |
