# 1547. Minimum Cost to Cut a Stick

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/)

## Problem

A stick of length `n` must be cut at all positions in `cuts`, in any order. A cut costs the current length of the piece. Return the lowest total cost.

**Example**
```
n = 7, cuts = [1,3,4,5]   → 16
n = 9, cuts = [5,6,1,4,2] → 22
```

**Constraints**
* `1 <= cuts.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-order](v1-try-every-order/README.md) | Try every order | `O(3^c)` | `O(c)` | [▶ animation](v1-try-every-order/animation/index.html) |
| [v2-dp-over-pieces-between-cuts](v2-dp-over-pieces-between-cuts/README.md) | DP over pieces between cuts | `O(c³)` | `O(c²)` | [▶ animation](v2-dp-over-pieces-between-cuts/animation/index.html) |
