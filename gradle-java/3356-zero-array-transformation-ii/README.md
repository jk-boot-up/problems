# 3356. Zero Array Transformation II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/zero-array-transformation-ii/)

## Problem

Query `[l, r, v]` allows each number in `l … r` to be reduced by at most `v`, chosen separately per index. Return the smallest `k` for which the first `k` queries can make all numbers 0, or `-1`.

**Example**
```
[2,0,2], [[0,2,1],[0,2,1],[1,1,3]] → 2
[4,3,2,1], [[1,3,2],[0,2,1]]       → -1
```

**Constraints**
* up to `10^5` numbers and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-over-k](v1-binary-search-over-k/README.md) | Binary search over k | `O((n + q) log q)` | `O(n)` | [▶ animation](v1-binary-search-over-k/animation/index.html) |
| [v2-use-queries-only-on-demand](v2-use-queries-only-on-demand/README.md) | Use queries only on demand | `O(n + q)` | `O(n)` | [▶ animation](v2-use-queries-only-on-demand/animation/index.html) |
