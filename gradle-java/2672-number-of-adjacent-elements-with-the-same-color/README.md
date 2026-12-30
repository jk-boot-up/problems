# 2672. Number of Adjacent Elements With the Same Color

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/)

## Problem

`n` elements start uncoloured (0). Each query `[index, color]` colours one element. Return after each query how many neighbouring pairs have the same colour, not counting uncoloured elements.

**Example**
```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] → [0,1,1,0,2]
n = 1, queries = [[0,100000]]                    → [0]
```

**Constraints**
* up to `10^5` elements and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-again-after-each-query](v1-count-again-after-each-query/README.md) | Count again after each query | `O(n · q)` | `O(n)` | [▶ animation](v1-count-again-after-each-query/animation/index.html) |
| [v2-update-only-the-two-neighbours](v2-update-only-the-two-neighbours/README.md) | Update only the two neighbours | `O(n + q)` | `O(n)` | [▶ animation](v2-update-only-the-two-neighbours/animation/index.html) |
