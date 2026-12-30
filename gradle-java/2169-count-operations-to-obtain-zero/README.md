# 2169. Count Operations to Obtain Zero

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-operations-to-obtain-zero/)

## Problem

In each operation, subtract the smaller number from the larger one (`num2` from `num1` if they are equal). Return the number of operations until one of them is 0.

**Example**
```
2, 3   → 3
10, 10 → 1
```

**Constraints**
* `0 <= num1, num2 <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-subtract-step-by-step](v1-subtract-step-by-step/README.md) | Subtract step by step | `O(max(a, b))` | `O(1)` | [▶ animation](v1-subtract-step-by-step/animation/index.html) |
| [v2-euclid-s-algorithm](v2-euclid-s-algorithm/README.md) | Euclid's algorithm | `O(log min(a, b))` | `O(1)` | [▶ animation](v2-euclid-s-algorithm/animation/index.html) |
