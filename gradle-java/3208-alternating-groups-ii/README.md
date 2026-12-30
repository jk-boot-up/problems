# 3208. Alternating Groups II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alternating-groups-ii/)

## Problem

`colors` is a circle of red (0) and blue (1) tiles. Count the groups of `k` neighbouring tiles whose colours alternate.

**Example**
```
[0,1,0,1,0], k = 3     → 3
[0,1,0,0,1,0,1], k = 6 → 2
[1,1,0,1], k = 4       → 0
```

**Constraints**
* `3 <= k <= colors.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-group](v1-check-every-group/README.md) | Check every group | `O(n · k)` | `O(1)` | [▶ animation](v1-check-every-group/animation/index.html) |
| [v2-length-of-the-alternating-run](v2-length-of-the-alternating-run/README.md) | Length of the alternating run | `O(n + k)` | `O(1)` | [▶ animation](v2-length-of-the-alternating-run/animation/index.html) |
