# 1206. Design Skiplist

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-skiplist/)

## Problem

Design a skip list without built-in libraries: `search(target)`, `add(num)` (duplicates allowed) and `erase(num)` (removes one copy, false if there is none), each in O(log n) on average.

**Example**
```
add(1), add(2), add(3), search(0) → false
add(4), search(1) → true
erase(0) → false, erase(1) → true, search(1) → false
```

**Constraints**
* up to `5 * 10^4` calls, values up to `2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-linked-list](v1-sorted-linked-list/README.md) | Sorted linked list | `O(n)` | `O(n)` | [▶ animation](v1-sorted-linked-list/animation/index.html) |
| [v2-skip-list](v2-skip-list/README.md) | Skip list | `O(log n)` | `O(n)` | [▶ animation](v2-skip-list/animation/index.html) |
