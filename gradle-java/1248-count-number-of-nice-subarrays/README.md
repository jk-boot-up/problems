# 1248. Count Number of Nice Subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-nice-subarrays/)

## Problem

Return the number of contiguous subarrays with exactly `k` odd numbers.

**Example**
```
[1,1,2,1,1], k = 3           → 2
[2,4,6], k = 1               → 0
[2,2,2,1,2,2,1,2,2,2], k = 2 → 16
```

**Constraints**
* `1 <= nums.length <= 50000`, `1 <= k <= nums.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-every-start](v1-extend-every-start/README.md) | Extend every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-every-start/animation/index.html) |
| [v2-prefix-counts-of-odd-numbers](v2-prefix-counts-of-odd-numbers/README.md) | Prefix counts of odd numbers | `O(n)` | `O(n)` | [▶ animation](v2-prefix-counts-of-odd-numbers/animation/index.html) |
| [v3-window-with-a-count-of-starts](v3-window-with-a-count-of-starts/README.md) | Window with a count of starts | `O(n)` | `O(1)` | [▶ animation](v3-window-with-a-count-of-starts/animation/index.html) |
