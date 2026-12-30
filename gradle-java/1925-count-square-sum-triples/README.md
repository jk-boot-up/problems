# 1925. Count Square Sum Triples

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-square-sum-triples/)

## Problem

Return the number of triples `(a, b, c)` with `1 <= a, b, c <= n` and `a² + b² = c²`. `(3, 4, 5)` and `(4, 3, 5)` are different.

**Example**
```
n = 5  → 2
n = 10 → 4
```

**Constraints**
* `1 <= n <= 250`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-pointers-for-each-c](v1-two-pointers-for-each-c/README.md) | Two pointers for each c | `O(n²)` | `O(1)` | [▶ animation](v1-two-pointers-for-each-c/animation/index.html) |
| [v2-compute-c-from-a-and-b](v2-compute-c-from-a-and-b/README.md) | Compute c from a and b | `O(n²)` | `O(1)` | [▶ animation](v2-compute-c-from-a-and-b/animation/index.html) |
