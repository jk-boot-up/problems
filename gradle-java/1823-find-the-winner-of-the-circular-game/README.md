# 1823. Find the Winner of the Circular Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-winner-of-the-circular-game/)

## Problem

Friends 1 to `n` sit in a circle. Starting at friend 1, count `k` friends clockwise including the start; the last one counted leaves. Continue from the next friend until one is left. Return the winner.

**Example**
```
n = 5, k = 2 → 3
n = 6, k = 5 → 1
```

**Constraints**
* `1 <= k <= n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-with-a-queue](v1-simulate-with-a-queue/README.md) | Simulate with a queue | `O(n · k)` | `O(n)` | [▶ animation](v1-simulate-with-a-queue/animation/index.html) |
| [v2-josephus-formula](v2-josephus-formula/README.md) | Josephus formula | `O(n)` | `O(1)` | [▶ animation](v2-josephus-formula/animation/index.html) |
