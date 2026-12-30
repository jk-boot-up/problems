# 155. Min Stack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/min-stack/)

## Problem

Design a stack that supports `push(val)`, `pop()`, `top()` and `getMin()` (the smallest element in the stack), each in **O(1)** time.
`pop`, `top` and `getMin` are only called on a non-empty stack.

**Example**
```
push(-2), push(0), push(-3)
getMin() → -3
pop()
top()    → 0
getMin() → -2
```

**Constraints**
* `-2^31 <= val <= 2^31 - 1`; at most `3 * 10^4` calls.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-minimum](v1-search-the-minimum/README.md) | Search the minimum | `O(n)` | `O(n)` | [▶ animation](v1-search-the-minimum/animation/index.html) |
| [v2-value-and-minimum-pairs](v2-value-and-minimum-pairs/README.md) | Value-and-minimum pairs | `O(1)` | `O(n)` | [▶ animation](v2-value-and-minimum-pairs/animation/index.html) |
