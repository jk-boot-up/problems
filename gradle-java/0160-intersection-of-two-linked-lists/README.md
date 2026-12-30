# 160. Intersection of Two Linked Lists

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/intersection-of-two-linked-lists/)

## Problem

Two singly linked lists may merge into a shared tail. Return the first shared **node**, or `null` if they do not intersect. Do not modify
the lists.

**Example**
```
A: 4 → 1 ↘
            8 → 4 → 5
B: 5 → 6 → 1 ↗          → the node with value 8
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`

**Follow-up:** O(m + n) time and O(1) memory.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remember-the-nodes](v1-remember-the-nodes/README.md) | Remember the nodes | `O(m + n)` | `O(m)` | [▶ animation](v1-remember-the-nodes/animation/index.html) |
| [v2-equal-rests](v2-equal-rests/README.md) | Equal rests | `O(m + n)` | `O(1)` | [▶ animation](v2-equal-rests/animation/index.html) |
| [v3-switching-pointers](v3-switching-pointers/README.md) | Switching pointers | `O(m + n)` | `O(1)` | [▶ animation](v3-switching-pointers/animation/index.html) |
