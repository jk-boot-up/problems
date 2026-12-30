# 2965. Find Missing and Repeated Values

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-missing-and-repeated-values/)

## Problem

An `n × n` grid contains the numbers `1 … n²`, but `a` occurs twice and `b` is missing. Return `[a, b]`.

**Example**
```
[[1,3],[2,2]]             → [2,4]
[[9,1,7],[8,9,2],[3,4,6]] → [9,5]
```

**Constraints**
* `2 <= n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-numbers](v1-count-the-numbers/README.md) | Count the numbers | `O(n²)` | `O(n²)` | [▶ animation](v1-count-the-numbers/animation/index.html) |
| [v2-sum-and-sum-of-squares](v2-sum-and-sum-of-squares/README.md) | Sum and sum of squares | `O(n²)` | `O(1)` | [▶ animation](v2-sum-and-sum-of-squares/animation/index.html) |
