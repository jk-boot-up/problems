# 237. Delete Node in a Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-node-in-a-linked-list/)

## Problem

You are given only a reference to a node in a singly linked list (not the head). The node is not the tail and all values are unique.
Delete that node's value from the list: afterwards the list should read the same as before, minus that value.

**Example**
```
head = [4,5,1,9], node = 5 → [4,1,9]
head = [4,5,1,9], node = 1 → [4,5,9]
```

**Constraints**
* `2 <= n <= 1000`; the given node is not the last one

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-move-all-following-values](v1-move-all-following-values/README.md) | Move all following values | `O(n)` | `O(1)` | [▶ animation](v1-move-all-following-values/animation/index.html) |
| [v2-copy-the-next-node](v2-copy-the-next-node/README.md) | Copy the next node | `O(1)` | `O(1)` | [▶ animation](v2-copy-the-next-node/animation/index.html) |
