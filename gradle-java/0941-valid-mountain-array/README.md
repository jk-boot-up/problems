# 941. Valid Mountain Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-mountain-array/)

## Problem

An array is a mountain if it has at least 3 elements, first rises strictly and then falls strictly, both at least once. Return whether `arr` is one.

**Example**
```
[2,1]     → false
[3,5,5]   → false
[0,3,2,1] → true
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-up-then-down](v1-walk-up-then-down/README.md) | Walk up, then down | `O(n)` | `O(1)` | [▶ animation](v1-walk-up-then-down/animation/index.html) |
| [v2-climb-from-both-sides](v2-climb-from-both-sides/README.md) | Climb from both sides | `O(n)` | `O(1)` | [▶ animation](v2-climb-from-both-sides/animation/index.html) |
