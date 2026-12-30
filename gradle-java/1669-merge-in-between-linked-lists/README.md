# 1669. Merge In Between Linked Lists

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/merge-in-between-linked-lists/)

## Problem

Remove the nodes from position `a` to `b` (0-based) of `list1` and put `list2` in their place.

**Example**
```
[10,1,13,6,9,5], a = 3, b = 4, [1000000,1000001,1000002] → [10,1,13,1000000,1000001,1000002,5]
```

**Constraints**
* `1 <= a <= b < list1.length - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rebuild-from-arrays](v1-rebuild-from-arrays/README.md) | Rebuild from arrays | `O(n + m)` | `O(n + m)` | [▶ animation](v1-rebuild-from-arrays/animation/index.html) |
| [v2-relink-two-borders](v2-relink-two-borders/README.md) | Relink two borders | `O(n + m)` | `O(1)` | [▶ animation](v2-relink-two-borders/animation/index.html) |
