# 3399. Smallest Substring With Identical Characters II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-substring-with-identical-characters-ii/)

## Problem

Flip at most `numOps` characters of the binary string `s`. Return the smallest possible length of the longest group of equal characters.

**Example**
```
"000001", numOps = 1 → 2
"0000", numOps = 2   → 1
"0101", numOps = 0   → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-split-the-longest-group](v1-split-the-longest-group/README.md) | Split the longest group | `O(n + k log n)` | `O(n)` | [▶ animation](v1-split-the-longest-group/animation/index.html) |
| [v2-search-the-allowed-length](v2-search-the-allowed-length/README.md) | Search the allowed length | `O(n log n)` | `O(1)` | [▶ animation](v2-search-the-allowed-length/animation/index.html) |
