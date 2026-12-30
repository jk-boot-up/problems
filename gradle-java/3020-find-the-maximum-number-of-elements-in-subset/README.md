# 3020. Find the Maximum Number of Elements in Subset

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/)

## Problem

Choose a subset that can be arranged as `x, x², x⁴, …, x^k, …, x⁴, x², x`: the middle occurs once, all others twice. Return its largest size.

**Example**
```
[5,4,1,2,2] → 3   (2, 4, 2)
[1,3,2,4]   → 1
```

**Constraints**
* `2 <= n <= 10^5`, numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-by-scanning](v1-count-by-scanning/README.md) | Count by scanning | `O(n²)` | `O(1)` | [▶ animation](v1-count-by-scanning/animation/index.html) |
| [v2-follow-the-squares](v2-follow-the-squares/README.md) | Follow the squares | `O(n)` | `O(n)` | [▶ animation](v2-follow-the-squares/animation/index.html) |
