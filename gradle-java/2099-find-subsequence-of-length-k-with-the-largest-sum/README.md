# 2099. Find Subsequence of Length K With the Largest Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/)

## Problem

Return any subsequence of length `k` with the largest sum. The elements must keep their original order.

**Example**
```
[2,1,3,3], k = 2   → [3,3]
[-1,-2,3,4], k = 3 → [-1,3,4]
```

**Constraints**
* `1 <= k <= nums.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-the-smallest-repeatedly](v1-remove-the-smallest-repeatedly/README.md) | Remove the smallest repeatedly | `O(n · (n - k))` | `O(n)` | [▶ animation](v1-remove-the-smallest-repeatedly/animation/index.html) |
| [v2-heap-with-the-k-largest](v2-heap-with-the-k-largest/README.md) | Heap with the k largest | `O(n log k)` | `O(k)` | [▶ animation](v2-heap-with-the-k-largest/animation/index.html) |
