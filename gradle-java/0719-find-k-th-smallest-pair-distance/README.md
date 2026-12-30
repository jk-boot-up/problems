# 719. Find K-th Smallest Pair Distance

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-k-th-smallest-pair-distance/)

## Problem

The distance of a pair is `|nums[i] - nums[j]|`. Return the `k`-th smallest distance among all pairs `i < j`.

**Example**
```
[1,3,1], k = 1 → 0
[1,1,1], k = 2 → 0
[1,6,1], k = 3 → 5
```

**Constraints**
* `2 <= n <= 10^4`, values up to `10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-distance](v1-count-every-distance/README.md) | Count every distance | `O(n² + V)` | `O(V)` | [▶ animation](v1-count-every-distance/animation/index.html) |
| [v2-search-the-distance-count-pairs](v2-search-the-distance-count-pairs/README.md) | Search the distance, count pairs | `O(n log n + n log V)` | `O(1)` | [▶ animation](v2-search-the-distance-count-pairs/animation/index.html) |
