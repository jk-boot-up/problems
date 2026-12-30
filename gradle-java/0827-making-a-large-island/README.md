# 827. Making A Large Island

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/making-a-large-island/)

## Problem

In an `n x n` grid of 0s and 1s you may change at most one `0` to `1`. Return the size of the largest island (4-directional) you can get.

**Example**
```
[[1,0],[0,1]] → 3
[[1,1],[1,0]] → 4
[[1,1],[1,1]] → 4
```

**Constraints**
* `1 <= n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-flip-each-zero-and-flood](v1-flip-each-zero-and-flood/README.md) | Flip each zero and flood | `O(n^4)` | `O(n²)` | [▶ animation](v1-flip-each-zero-and-flood/animation/index.html) |
| [v2-label-islands-then-test-each-zero](v2-label-islands-then-test-each-zero/README.md) | Label islands, then test each zero | `O(n²)` | `O(n²)` | [▶ animation](v2-label-islands-then-test-each-zero/animation/index.html) |
