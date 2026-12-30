# 460. LFU Cache

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lfu-cache/)

## Problem

Design a cache with a fixed `capacity` that evicts the **least frequently used** key when full; ties go to the least recently used key.
`get` and `put` both count as a use, and each must run in O(1) average time.

**Example**
```
capacity = 2
put(1,1), put(2,2), get(1) → 1
put(3,3) evicts 2,  get(2) → -1, get(3) → 3
put(4,4) evicts 1,  get(1) → -1, get(3) → 3, get(4) → 4
```

**Constraints**
* `1 <= capacity <= 10^4`, up to `2 * 10^5` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-for-the-victim](v1-scan-for-the-victim/README.md) | Scan for the victim | `O(n)` | `O(n)` | [▶ animation](v1-scan-for-the-victim/animation/index.html) |
| [v2-frequency-buckets-with-doubly-linked-lists](v2-frequency-buckets-with-doubly-linked-lists/README.md) | Frequency buckets with doubly linked lists | `O(1)` | `O(capacity)` | [▶ animation](v2-frequency-buckets-with-doubly-linked-lists/animation/index.html) |
