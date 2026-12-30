# 703. Kth Largest Element in a Stream

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

## Problem

Implement `KthLargest(k, nums)` and `int add(val)`, which adds `val` to the stream and returns the current `k`-th largest element.

**Example**
```
KthLargest(3, [4,5,8,2]); add(3) → 4; add(5) → 5; add(10) → 5; add(9) → 8; add(4) → 8
```

**Constraints**
* `1 <= k <= 10^4`; at least `k` elements exist when `add` returns.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-list](v1-sorted-list/README.md) | Sorted list | `O(n)` | `O(n)` | [▶ animation](v1-sorted-list/animation/index.html) |
| [v2-min-heap-of-size-k](v2-min-heap-of-size-k/README.md) | Min-heap of size k | `O(log k)` | `O(k)` | [▶ animation](v2-min-heap-of-size-k/animation/index.html) |
