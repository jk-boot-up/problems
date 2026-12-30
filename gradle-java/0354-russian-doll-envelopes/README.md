# 354. Russian Doll Envelopes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/russian-doll-envelopes/)

## Problem

`envelopes[i] = [w, h]`. One envelope fits into another only if both its width and its height are strictly smaller (no rotation). Return the most
envelopes that can be nested.

**Example**
```
[[5,4],[6,4],[6,7],[2,3]] → 3   ([2,3] → [5,4] → [6,7])
[[1,1],[1,1],[1,1]]       → 1
```

**Constraints**
* `1 <= envelopes.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-quadratic-dp](v1-quadratic-dp/README.md) | Quadratic DP | `O(n²)` | `O(n)` | [▶ animation](v1-quadratic-dp/animation/index.html) |
| [v2-sort-then-longest-increasing-subsequence](v2-sort-then-longest-increasing-subsequence/README.md) | Sort, then longest increasing subsequence | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-then-longest-increasing-subsequence/animation/index.html) |
