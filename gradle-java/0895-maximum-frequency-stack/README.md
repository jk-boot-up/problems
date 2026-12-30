# 895. Maximum Frequency Stack

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-frequency-stack/)

## Problem

Design a stack with `push(val)` and `pop()`, which removes and returns the most frequent value; among equally frequent ones, the one closest to the top.

**Example**
```
push 5, 7, 5, 7, 4, 5; pop → 5, pop → 7, pop → 5, pop → 4
```

**Constraints**
* up to `2 * 10^4` calls; `pop` is never called on an empty stack

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-heap-of-frequency-time](v1-heap-of-frequency-time/README.md) | Heap of (frequency, time) | `O(log n)` | `O(n)` | [▶ animation](v1-heap-of-frequency-time/animation/index.html) |
| [v2-a-stack-for-every-frequency](v2-a-stack-for-every-frequency/README.md) | A stack for every frequency | `O(1)` | `O(n)` | [▶ animation](v2-a-stack-for-every-frequency/animation/index.html) |
