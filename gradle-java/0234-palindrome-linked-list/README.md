# 234. Palindrome Linked List

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-linked-list/)

## Problem

Return `true` if a singly linked list reads the same forward and backward.

**Example**
```
1 → 2 → 2 → 1 → true,   1 → 2 → false
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** O(n) time and O(1) space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-copy-the-values](v1-copy-the-values/README.md) | Copy the values | `O(n)` | `O(n)` | [▶ animation](v1-copy-the-values/animation/index.html) |
| [v2-reverse-second-half](v2-reverse-second-half/README.md) | Reverse second half | `O(n)` | `O(1)` | [▶ animation](v2-reverse-second-half/animation/index.html) |
