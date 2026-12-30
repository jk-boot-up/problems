# 632. Smallest Range Covering Elements from K Lists

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/)

## Problem

Given `k` sorted lists, return the smallest range `[a, b]` containing at least one number of each. A range is smaller if it is shorter, or equally long with a smaller start.

**Example**
```
[[4,10,15,24,26],[0,9,12,20],[5,18,22,30]] → [20,24]
[[1,2,3],[1,2,3],[1,2,3]]                  → [1,1]
```

**Constraints**
* `1 <= k <= 3500`, lists of up to 50 numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-merge-and-slide-a-window](v1-merge-and-slide-a-window/README.md) | Merge and slide a window | `O(N log N)` | `O(N)` | [▶ animation](v1-merge-and-slide-a-window/animation/index.html) |
| [v2-heap-with-one-element-per-list](v2-heap-with-one-element-per-list/README.md) | Heap with one element per list | `O(N log k)` | `O(k)` | [▶ animation](v2-heap-with-one-element-per-list/animation/index.html) |
