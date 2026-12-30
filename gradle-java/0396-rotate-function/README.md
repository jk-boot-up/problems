# 396. Rotate Function

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotate-function/)

## Problem

Let `arr_k` be `nums` rotated by `k` positions clockwise, and `F(k) = 0 * arr_k[0] + 1 * arr_k[1] + ... + (n - 1) * arr_k[n - 1]`. Return the largest of `F(0), ..., F(n - 1)`.

**Example**
```
[4,3,2,6] → 26   (F = 25, 16, 23, 26)
[100]     → 0
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compute-every-rotation](v1-compute-every-rotation/README.md) | Compute every rotation | `O(n²)` | `O(1)` | [▶ animation](v1-compute-every-rotation/animation/index.html) |
| [v2-update-from-the-previous-rotation](v2-update-from-the-previous-rotation/README.md) | Update from the previous rotation | `O(n)` | `O(1)` | [▶ animation](v2-update-from-the-previous-rotation/animation/index.html) |
