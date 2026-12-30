# 1049. Last Stone Weight II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-stone-weight-ii/)

## Problem

Smash two stones: equal ones vanish, otherwise a stone with the difference remains. Return the smallest possible weight of the last stone (0 if none is left).

**Example**
```
[2,7,4,1,8,1]    → 1
[31,26,33,21,40] → 5
```

**Constraints**
* `1 <= stones.length <= 30`, `1 <= stones[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-signs](v1-try-all-signs/README.md) | Try all signs | `O(2^n)` | `O(n)` | [▶ animation](v1-try-all-signs/animation/index.html) |
| [v2-subset-sums-up-to-half](v2-subset-sums-up-to-half/README.md) | Subset sums up to half | `O(n · W)` | `O(W)` | [▶ animation](v2-subset-sums-up-to-half/animation/index.html) |
