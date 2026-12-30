# 61. Rotate List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotate-list/)

## Problem

Rotate a linked list to the right by `k` places and return the new head.

**Example 1**
```
Input:  1 → 2 → 3 → 4 → 5, k = 2
Output: 4 → 5 → 1 → 2 → 3
```

**Example 2**
```
Input:  0 → 1 → 2, k = 4
Output: 2 → 0 → 1
```

**Constraints**
* `0 <= n <= 500`; `0 <= k <= 2 * 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-step-at-a-time](v1-one-step-at-a-time/README.md) | One step at a time | `O(n²)` | `O(1)` | [▶ animation](v1-one-step-at-a-time/animation/index.html) |
| [v2-ring-and-cut](v2-ring-and-cut/README.md) | Ring and cut | `O(n)` | `O(1)` | [▶ animation](v2-ring-and-cut/animation/index.html) |
