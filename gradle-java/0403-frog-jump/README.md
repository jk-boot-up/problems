# 403. Frog Jump

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/frog-jump/)

## Problem

Stones lie at increasing positions, the first at 0. The first jump must be 1 unit. After a jump of `k` units, the next one must be `k - 1`, `k` or `k + 1` units forward, landing on a stone. Return whether the frog can reach the last stone.

**Example**
```
[0,1,3,5,6,8,12,17]  → true
[0,1,2,3,4,8,9,11]   → false
```

**Constraints**
* `2 <= stones.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-recursion](v1-plain-recursion/README.md) | Plain recursion | `O(3^n)` | `O(n)` | [▶ animation](v1-plain-recursion/animation/index.html) |
| [v2-set-of-jump-lengths-per-stone](v2-set-of-jump-lengths-per-stone/README.md) | Set of jump lengths per stone | `O(n²)` | `O(n²)` | [▶ animation](v2-set-of-jump-lengths-per-stone/animation/index.html) |
