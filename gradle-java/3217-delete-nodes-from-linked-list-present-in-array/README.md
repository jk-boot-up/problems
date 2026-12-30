# 3217. Delete Nodes From Linked List Present in Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/)

## Problem

Remove all nodes whose value occurs in `nums` from the linked list and return its head. At least one node remains.

**Example**
```
nums = [1,2,3], [1,2,3,4,5] → [4,5]
nums = [1], [1,2,1,2,1,2]   → [2,2,2]
```

**Constraints**
* up to `10^5` numbers and nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-in-the-array](v1-search-in-the-array/README.md) | Search in the array | `O(n · m)` | `O(1)` | [▶ animation](v1-search-in-the-array/animation/index.html) |
| [v2-set-and-dummy-node](v2-set-and-dummy-node/README.md) | Set and dummy node | `O(n + m)` | `O(m)` | [▶ animation](v2-set-and-dummy-node/animation/index.html) |
