# 96. Unique Binary Search Trees

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-binary-search-trees/)

## Problem

Return the number of structurally unique BSTs that store exactly the values `1..n`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 19`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-over-the-root](v1-recursion-over-the-root/README.md) | Recursion over the root | `O(3ⁿ)` | `O(n)` | [▶ animation](v1-recursion-over-the-root/animation/index.html) |
| [v2-catalan-dp](v2-catalan-dp/README.md) | Catalan DP | `O(n²)` | `O(n)` | [▶ animation](v2-catalan-dp/animation/index.html) |
| [v3-catalan-formula](v3-catalan-formula/README.md) | Catalan formula | `O(n)` | `O(1)` | [▶ animation](v3-catalan-formula/animation/index.html) |
