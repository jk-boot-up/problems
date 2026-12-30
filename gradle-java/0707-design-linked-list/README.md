# 707. Design Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-linked-list/)

## Problem

Implement a list without library classes: `get(index)` (or -1), `addAtHead`, `addAtTail`, `addAtIndex(index, val)` (insert before this index; at the end if `index` equals the length; ignore larger ones), `deleteAtIndex(index)`.

**Example**
```
addAtHead(1), addAtTail(3), addAtIndex(1, 2) → 1, 2, 3
get(1) → 2, deleteAtIndex(1), get(1) → 3
```

**Constraints**
* up to `2000` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-singly-linked](v1-singly-linked/README.md) | Singly linked | `O(n)` | `O(n)` | [▶ animation](v1-singly-linked/animation/index.html) |
| [v2-doubly-linked-with-sentinels](v2-doubly-linked-with-sentinels/README.md) | Doubly linked with sentinels | `O(n)` | `O(n)` | [▶ animation](v2-doubly-linked-with-sentinels/animation/index.html) |
