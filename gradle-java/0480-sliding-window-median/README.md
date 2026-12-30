# 480. Sliding Window Median

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-window-median/)

## Problem

A window of size `k` slides over `nums` one step at a time. Return the median of each window (for even `k`, the mean of the two middle values).

**Example**
```
[1,3,-1,-3,5,3,6,7], k = 3   → [1,-1,-1,3,5,6]
[1,2,3,4,2,3,1,4,2], k = 3   → [2,3,3,3,2,3,2]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-window](v1-sorted-window/README.md) | Sorted window | `O(n · k)` | `O(k)` | [▶ animation](v1-sorted-window/animation/index.html) |
| [v2-two-balanced-halves](v2-two-balanced-halves/README.md) | Two balanced halves | `O(n log k)` | `O(k)` | [▶ animation](v2-two-balanced-halves/animation/index.html) |
