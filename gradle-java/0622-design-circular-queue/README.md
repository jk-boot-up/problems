# 622. Design Circular Queue

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-circular-queue/)

## Problem

Implement a fixed-capacity circular queue:

* `MyCircularQueue(int k)`
* `boolean enQueue(int value)`, `boolean deQueue()` — return `false` when full / empty.
* `int Front()`, `int Rear()` — return `-1` when empty.
* `boolean isEmpty()`, `boolean isFull()`

**Example**
```
k = 3: enQueue(1) true, enQueue(2) true, enQueue(3) true, enQueue(4) false,
Rear() 3, isFull() true, deQueue() true, enQueue(4) true, Rear() 4
```

**Constraints**
* `1 <= k <= 1000`, up to 3000 calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-linked-nodes](v1-linked-nodes/README.md) | Linked nodes | `O(1)` | `O(k)` | [▶ animation](v1-linked-nodes/animation/index.html) |
| [v2-array-with-head-and-size](v2-array-with-head-and-size/README.md) | Array with head and size | `O(1)` | `O(k)` | [▶ animation](v2-array-with-head-and-size/animation/index.html) |
