# 1606. Find Servers That Handled Most Number of Requests

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-servers-that-handled-most-number-of-requests/)

## Problem

Request `i` arrives at `arrival[i]` and takes `load[i]`. It goes to server `i % k` if this one is free, otherwise to the next free one in circular order; if all are busy, it is dropped. Return all servers that handled the most requests, in any order.

**Example**
```
k = 3, arrival = [1,2,3,4,5], load = [5,2,3,3,3] → [1]
k = 3, arrival = [1,2,3], load = [10,12,11]      → [0,1,2]
```

**Constraints**
* up to `10^5` servers and requests, arrival strictly increasing

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-ask-one-server-after-another](v1-ask-one-server-after-another/README.md) | Ask one server after another | `O(n · k)` | `O(k)` | [▶ animation](v1-ask-one-server-after-another/animation/index.html) |
| [v2-sorted-set-and-heap](v2-sorted-set-and-heap/README.md) | Sorted set and heap | `O((n + k) log k)` | `O(k)` | [▶ animation](v2-sorted-set-and-heap/animation/index.html) |
