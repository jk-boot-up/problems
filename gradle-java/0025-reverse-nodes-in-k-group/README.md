# 25. Reverse Nodes in k-Group

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-nodes-in-k-group/)

## Problem

Reverse the nodes of a linked list `k` at a time and return the new head. If the number of remaining nodes is less than `k`,
leave them as they are. Only change the links, not the values.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, k = 2
Output: 2 → 1 → 4 → 3 → 5
```

**Example 2**
```
Input:  head = 1 → 2 → 3 → 4 → 5, k = 3
Output: 3 → 2 → 1 → 4 → 5
```

**Constraints**
* `1 <= k <= n <= 5000`

**Follow-up:** O(1) extra memory.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-nodes-in-an-array](v1-nodes-in-an-array/README.md) | Nodes in an array | `O(n)` | `O(n)` | [▶ animation](v1-nodes-in-an-array/animation/index.html) |
| [v2-iterative-group-reversal](v2-iterative-group-reversal/README.md) | Iterative group reversal | `O(n)` | `O(1)` | [▶ animation](v2-iterative-group-reversal/animation/index.html) |
