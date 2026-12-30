# 2074. Reverse Nodes in Even Length Groups

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/)

## Problem

The nodes are divided into groups of 1, 2, 3, … nodes; the last group may be incomplete. Reverse every group whose real length is even and return the head.

**Example**
```
[5,2,6,3,9,1,7,3,8,4] → [5,6,2,3,9,1,4,8,3,7]
[1,1,0,6]             → [1,0,1,6]
[1,1,0,6,5]           → [1,0,1,5,6]
```

**Constraints**
* up to `10^5` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-swap-values-in-an-array](v1-swap-values-in-an-array/README.md) | Swap values in an array | `O(n)` | `O(n)` | [▶ animation](v1-swap-values-in-an-array/animation/index.html) |
| [v2-count-each-group-then-reverse-it](v2-count-each-group-then-reverse-it/README.md) | Count each group, then reverse it | `O(n)` | `O(1)` | [▶ animation](v2-count-each-group-then-reverse-it/animation/index.html) |
