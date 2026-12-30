# 72. Edit Distance

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/edit-distance/)

## Problem

Return the minimum number of operations (insert a character, delete a character, replace a character) to convert `word1` into `word2`.

**Example**
```
horse → ros:  3  (replace h→r, delete r, delete e)
intention → execution:  5
```

**Constraints**
* `0 <= word1.length, word2.length <= 500`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(3^(m+n))` | `O(m + n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-2d-dp-table](v2-2d-dp-table/README.md) | 2D DP table | `O(m·n)` | `O(m·n)` | [▶ animation](v2-2d-dp-table/animation/index.html) |
