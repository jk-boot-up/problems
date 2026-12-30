# 203. Remove Linked List Elements

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-linked-list-elements/)

## Problem

Remove all nodes with the value `val` from a linked list and return the new head.

**Example**
```
[1,2,6,3,4,5,6], val = 6 → [1,2,3,4,5]
[7,7,7,7], val = 7       → []
```

**Constraints**
* up to `10^4` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(n)` | `O(n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-dummy-node](v2-dummy-node/README.md) | Dummy node | `O(n)` | `O(1)` | [▶ animation](v2-dummy-node/animation/index.html) |
