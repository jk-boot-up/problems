# 765. Couples Holding Hands

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/couples-holding-hands/)

## Problem

`2n` people sit in a row of sofas for two. Person `2k` and person `2k + 1` are a couple. Return the fewest swaps of two people so that each couple shares a sofa.

**Example**
```
[0,2,1,3] → 1
[3,2,0,1] → 0
```

**Constraints**
* `2 <= n <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-union-find-over-couples](v1-union-find-over-couples/README.md) | Union find over couples | `O(n log n)` | `O(n)` | [▶ animation](v1-union-find-over-couples/animation/index.html) |
| [v2-swap-the-partner-next-to-you](v2-swap-the-partner-next-to-you/README.md) | Swap the partner next to you | `O(n)` | `O(n)` | [▶ animation](v2-swap-the-partner-next-to-you/animation/index.html) |
