# 1523. Count Odd Numbers in an Interval Range

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/)

## Problem

Return how many odd numbers lie in `[low, high]` (inclusive).

**Example**
```
low = 3, high = 7  → 3   (3, 5, 7)
low = 8, high = 10 → 1   (9)
```

**Constraints**
* `0 <= low <= high <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-one-by-one](v1-count-one-by-one/README.md) | Count one by one | `O(n)` | `O(1)` | [▶ animation](v1-count-one-by-one/animation/index.html) |
| [v2-prefix-count-formula](v2-prefix-count-formula/README.md) | Prefix count formula | `O(1)` | `O(1)` | [▶ animation](v2-prefix-count-formula/animation/index.html) |
