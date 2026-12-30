# 2197. Replace Non-Coprime Numbers in Array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/replace-non-coprime-numbers-in-array/)

## Problem

As long as two neighbours have a common divisor greater than 1, replace them by their least common multiple. The order does not change the result. Return the final array.

**Example**
```
[6,4,3,2,7,6,2] → [12,7,6]
[2,2,1,1,3,3,3] → [2,1,1,3]
```

**Constraints**
* `1 <= n <= 10^5`; final values are at most `10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-the-beginning](v1-search-from-the-beginning/README.md) | Search from the beginning | `O(n² · log V)` | `O(n)` | [▶ animation](v1-search-from-the-beginning/animation/index.html) |
| [v2-merge-with-the-stack-top](v2-merge-with-the-stack-top/README.md) | Merge with the stack top | `O(n log V)` | `O(n)` | [▶ animation](v2-merge-with-the-stack-top/animation/index.html) |
