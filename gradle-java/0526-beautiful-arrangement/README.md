# 526. Beautiful Arrangement

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/beautiful-arrangement/)

## Problem

Count the permutations of `1 … n` in which for every position `i` (from 1) either `perm[i]` is divisible by `i` or `i` is divisible by `perm[i]`.

**Example**
```
n = 2 → 2
n = 1 → 1
```

**Constraints**
* `1 <= n <= 15`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-backtracking-from-the-back](v1-backtracking-from-the-back/README.md) | Backtracking from the back | `O(k)` | `O(n)` | [▶ animation](v1-backtracking-from-the-back/animation/index.html) |
| [v2-bit-mask-dp](v2-bit-mask-dp/README.md) | Bit mask DP | `O(n · 2^n)` | `O(2^n)` | [▶ animation](v2-bit-mask-dp/animation/index.html) |
