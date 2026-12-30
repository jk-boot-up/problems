# 1262. Greatest Sum Divisible by Three

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/greatest-sum-divisible-by-three/)

## Problem

Return the largest sum of elements of `nums` that is divisible by three (0 if nothing fits).

**Example**
```
[3,6,5,1,8] → 18
[4]         → 0
[1,2,3,4,4] → 12
```

**Constraints**
* `1 <= nums.length <= 4 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-as-little-as-possible](v1-remove-as-little-as-possible/README.md) | Remove as little as possible | `O(n)` | `O(1)` | [▶ animation](v1-remove-as-little-as-possible/animation/index.html) |
| [v2-best-sum-per-remainder](v2-best-sum-per-remainder/README.md) | Best sum per remainder | `O(n)` | `O(1)` | [▶ animation](v2-best-sum-per-remainder/animation/index.html) |
