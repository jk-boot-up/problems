# 2130. Maximum Twin Sum of a Linked List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/)

## Problem

In a linked list of even length `n`, node `i` and node `n - 1 - i` are twins. Return the maximum twin sum.

**Example**
```
5→4→2→1 → 6,   4→2→2→3 → 7,   1→100000 → 100001
```

**Constraints**
* `n` is even, `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-copy-the-values](v1-copy-the-values/README.md) | Copy the values | `O(n)` | `O(n)` | [▶ animation](v1-copy-the-values/animation/index.html) |
| [v2-reverse-second-half](v2-reverse-second-half/README.md) | Reverse second half | `O(n)` | `O(1)` | [▶ animation](v2-reverse-second-half/animation/index.html) |
