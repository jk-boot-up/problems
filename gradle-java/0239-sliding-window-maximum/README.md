# 239. Sliding Window Maximum

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-window-maximum/)

## Problem

A window of size `k` slides over `nums` from left to right. Return the maximum of each window position.

**Example**
```
nums = [1,3,-1,-3,5,3,6,7], k = 3 → [3,3,5,5,6,7]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-every-window](v1-search-every-window/README.md) | Search every window | `O(n · k)` | `O(1)` | [▶ animation](v1-search-every-window/animation/index.html) |
| [v2-max-heap-with-late-removal](v2-max-heap-with-late-removal/README.md) | Max-heap with late removal | `O(n log n)` | `O(n)` | [▶ animation](v2-max-heap-with-late-removal/animation/index.html) |
| [v3-monotonic-deque](v3-monotonic-deque/README.md) | Monotonic deque | `O(n)` | `O(k)` | [▶ animation](v3-monotonic-deque/animation/index.html) |
