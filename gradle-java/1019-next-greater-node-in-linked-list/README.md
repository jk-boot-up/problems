# 1019. Next Greater Node In Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-node-in-linked-list/)

## Problem

For each node of a linked list, find the value of the first later node with a strictly larger value, or 0.

**Example**
```
[2,1,5]     → [5,5,0]
[2,7,4,3,5] → [7,0,5,5,0]
```

**Constraints**
* up to `10^4` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-ahead-from-each-node](v1-search-ahead-from-each-node/README.md) | Search ahead from each node | `O(n²)` | `O(1)` | [▶ animation](v1-search-ahead-from-each-node/animation/index.html) |
| [v2-waiting-nodes-on-a-stack](v2-waiting-nodes-on-a-stack/README.md) | Waiting nodes on a stack | `O(n)` | `O(n)` | [▶ animation](v2-waiting-nodes-on-a-stack/animation/index.html) |
