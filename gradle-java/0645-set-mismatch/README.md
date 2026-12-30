# 645. Set Mismatch

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/set-mismatch/)

## Problem

A set held `1..n`, but one number was duplicated, replacing another. Given the resulting array `nums`, return `[duplicate, missing]`.

**Example**
```
[1,2,2,4] → [2,3],   [1,1] → [1,2]
```

**Constraints**
* `2 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-each-number-by-a-search](v1-count-each-number-by-a-search/README.md) | Count each number by a search | `O(n²)` | `O(1)` | [▶ animation](v1-count-each-number-by-a-search/animation/index.html) |
| [v2-counting-array](v2-counting-array/README.md) | Counting array | `O(n)` | `O(n)` | [▶ animation](v2-counting-array/animation/index.html) |
| [v3-sums-and-squares](v3-sums-and-squares/README.md) | Sums and squares | `O(n)` | `O(1)` | [▶ animation](v3-sums-and-squares/animation/index.html) |
