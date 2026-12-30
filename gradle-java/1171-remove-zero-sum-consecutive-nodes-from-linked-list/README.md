# 1171. Remove Zero Sum Consecutive Nodes from Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/)

## Problem

Repeatedly delete consecutive nodes whose sum is 0 until there are none. Return the head of the remaining list; any valid result is accepted.

**Example**
```
[1,2,-3,3,1]  → [3,1]
[1,2,3,-3,4]  → [1,2,4]
[1,2,3,-3,-2] → [1]
```

**Constraints**
* up to `1000` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-each-node](v1-search-from-each-node/README.md) | Search from each node | `O(n²)` | `O(1)` | [▶ animation](v1-search-from-each-node/animation/index.html) |
| [v2-last-node-for-each-prefix-sum](v2-last-node-for-each-prefix-sum/README.md) | Last node for each prefix sum | `O(n)` | `O(n)` | [▶ animation](v2-last-node-for-each-prefix-sum/animation/index.html) |
