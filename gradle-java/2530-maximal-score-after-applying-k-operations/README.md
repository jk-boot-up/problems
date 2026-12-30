# 2530. Maximal Score After Applying K Operations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximal-score-after-applying-k-operations/)

## Problem

One operation chooses a number `x`, adds it to the score and replaces it by `ceil(x / 3)`. Return the largest score after exactly `k` operations.

**Example**
```
[10,10,10,10,10], k = 5 → 50
[1,10,3,3,3], k = 3     → 17   (10 + 4 + 3)
```

**Constraints**
* up to `10^5` numbers and operations, values up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-maximum](v1-search-the-maximum/README.md) | Search the maximum | `O(n · k)` | `O(1)` | [▶ animation](v1-search-the-maximum/animation/index.html) |
| [v2-always-take-the-maximum](v2-always-take-the-maximum/README.md) | Always take the maximum | `O(n + k log n)` | `O(n)` | [▶ animation](v2-always-take-the-maximum/animation/index.html) |
