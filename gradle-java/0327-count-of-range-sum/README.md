# 327. Count of Range Sum

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-of-range-sum/)

## Problem

Return how many subarrays have a sum in `[lower, upper]`.

**Example**
```
[-2,5,-1], lower = -2, upper = 2 → 3   (-2, -1, and all three together)
[0], lower = 0, upper = 0        → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, values in the `int` range

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-subarrays](v1-all-subarrays/README.md) | All subarrays | `O(n²)` | `O(1)` | [▶ animation](v1-all-subarrays/animation/index.html) |
| [v2-merge-sort-on-prefix-sums](v2-merge-sort-on-prefix-sums/README.md) | Merge sort on prefix sums | `O(n log n)` | `O(n)` | [▶ animation](v2-merge-sort-on-prefix-sums/animation/index.html) |
