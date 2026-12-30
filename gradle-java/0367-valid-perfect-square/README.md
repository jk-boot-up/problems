# 367. Valid Perfect Square

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-perfect-square/)

## Problem

Return `true` if `num` is a perfect square, without using a built-in square root.

**Example**
```
16 → true
14 → false
```

**Constraints**
* `1 <= num <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-subtract-odd-numbers](v1-subtract-odd-numbers/README.md) | Subtract odd numbers | `O(√n)` | `O(1)` | [▶ animation](v1-subtract-odd-numbers/animation/index.html) |
| [v2-binary-search-on-the-root](v2-binary-search-on-the-root/README.md) | Binary search on the root | `O(log n)` | `O(1)` | [▶ animation](v2-binary-search-on-the-root/animation/index.html) |
