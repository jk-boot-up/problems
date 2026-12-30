# 430. Flatten a Multilevel Doubly Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/)

## Problem

A doubly linked list may have child lists, which may have children too. Bring all nodes to one level: a child list follows directly after its parent node. Return the head; all child pointers must be null.

**Example**
```
1-2-3-4-5-6, child of 3: 7-8-9-10, child of 8: 11-12
→ 1-2-3-7-8-11-12-9-10-4-5-6
```

**Constraints**
* up to `1000` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-first-with-a-stack](v1-depth-first-with-a-stack/README.md) | Depth-first with a stack | `O(n)` | `O(n)` | [▶ animation](v1-depth-first-with-a-stack/animation/index.html) |
| [v2-insert-child-lists-on-the-way](v2-insert-child-lists-on-the-way/README.md) | Insert child lists on the way | `O(n)` | `O(1)` | [▶ animation](v2-insert-child-lists-on-the-way/animation/index.html) |
