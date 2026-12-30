# 278. First Bad Version

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/first-bad-version/)

## Problem

Versions `1..n` were released in order. Once a version is bad, every later version is bad too. Given an API `isBadVersion(v)`, find the
first bad version while calling the API as few times as possible.

In this project the API is passed to the constructor as an `IntPredicate`.

**Example**
```
n = 5, first bad = 4 → 4   (isBad(3) = false, isBad(5) = true, isBad(4) = true)
n = 1, first bad = 1 → 1
```

**Constraints**
* `1 <= bad <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-for-the-boundary](v1-binary-search-for-the-boundary/README.md) | Binary search for the boundary | `O(log n)` | `O(1)` | [▶ animation](v1-binary-search-for-the-boundary/animation/index.html) |
| [v2-jumps-by-powers-of-two](v2-jumps-by-powers-of-two/README.md) | Jumps by powers of two | `O(log n)` | `O(1)` | [▶ animation](v2-jumps-by-powers-of-two/animation/index.html) |
