# 1984. Minimum Difference Between Highest and Lowest of K Scores

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/)

## Problem

Choose `k` scores so that the difference between the highest and the lowest of them is as small as possible. Return this difference.

**Example**
```
[90], k = 1      → 0
[9,4,1,7], k = 2 → 2
```

**Constraints**
* `1 <= k <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-lowest-and-highest-scores](v1-try-all-lowest-and-highest-scores/README.md) | Try all lowest and highest scores | `O(n³)` | `O(1)` | [▶ animation](v1-try-all-lowest-and-highest-scores/animation/index.html) |
| [v2-neighbours-in-sorted-order](v2-neighbours-in-sorted-order/README.md) | Neighbours in sorted order | `O(n log n)` | `O(n)` | [▶ animation](v2-neighbours-in-sorted-order/animation/index.html) |
