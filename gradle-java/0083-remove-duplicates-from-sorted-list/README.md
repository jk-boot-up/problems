# 83. Remove Duplicates from Sorted List

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-list/)

## Problem

Given the head of a sorted linked list, delete duplicates so that each value appears once.

**Example**
```
[1,1,2]     → [1,2]
[1,1,2,3,3] → [1,2,3]
```

**Constraints**
* up to 300 nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(n)` | `O(n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-skip-equal-neighbours](v2-skip-equal-neighbours/README.md) | Skip equal neighbours | `O(n)` | `O(1)` | [▶ animation](v2-skip-equal-neighbours/animation/index.html) |
