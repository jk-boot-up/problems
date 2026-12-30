# 894. All Possible Full Binary Trees

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/all-possible-full-binary-trees/)

## Problem

In a full binary tree, every node has 0 or 2 children. Return all full binary trees with `n` nodes; all values are 0.

**Example**
```
n = 7 → 5 trees
n = 3 → [[0,0,0]]
```

**Constraints**
* `1 <= n <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-recursion](v1-plain-recursion/README.md) | Plain recursion | `O(3^(n/2) + trees)` | `O(2^n)` | [▶ animation](v1-plain-recursion/animation/index.html) |
| [v2-build-from-smaller-sizes](v2-build-from-smaller-sizes/README.md) | Build from smaller sizes | `O(2^n)` | `O(2^n)` | [▶ animation](v2-build-from-smaller-sizes/animation/index.html) |
