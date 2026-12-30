# 1721. Swapping Nodes in a Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/)

## Problem

Swap the **values** of the `k`-th node from the beginning and the `k`-th node from the end (1-indexed) and return the head.

**Example**
```
head = [1,2,3,4,5], k = 2 → [1,4,3,2,5]
head = [7,9,6,6,7,8,3,0,9,5], k = 5 → [7,9,6,6,8,7,3,0,9,5]
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-nodes-in-an-array](v1-nodes-in-an-array/README.md) | Nodes in an array | `O(n)` | `O(n)` | [▶ animation](v1-nodes-in-an-array/animation/index.html) |
| [v2-two-pointers-swap-values](v2-two-pointers-swap-values/README.md) | Two pointers, swap values | `O(n)` | `O(1)` | [▶ animation](v2-two-pointers-swap-values/animation/index.html) |
