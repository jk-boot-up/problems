# 741. Cherry Pickup

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup/)

## Problem

An `n x n` grid holds `1` (cherry), `0` (empty) or `-1` (thorn). Walk from the top-left to the bottom-right moving right or down, then back moving left or up,
picking up cherries (each only once) and avoiding thorns. Return the most cherries, or `0` if there is no way through.

**Example**
```
[[0,1,-1],[1,0,-1],[1,1,1]]  → 5
[[1,1,-1],[1,-1,1],[-1,1,1]] → 0
```

**Constraints**
* `1 <= n <= 50`, both corners are free of thorns

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-recursion-over-both-walkers](v1-memoized-recursion-over-both-walkers/README.md) | Memoized recursion over both walkers | `O(n³)` | `O(n³)` | [▶ animation](v1-memoized-recursion-over-both-walkers/animation/index.html) |
| [v2-two-walkers-at-once](v2-two-walkers-at-once/README.md) | Two walkers at once | `O(n³)` | `O(n²)` | [▶ animation](v2-two-walkers-at-once/animation/index.html) |
