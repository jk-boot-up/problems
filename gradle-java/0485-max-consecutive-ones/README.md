# 485. Max Consecutive Ones

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-consecutive-ones/)

## Problem

Return the maximum number of consecutive `1`s in a binary array.

**Example**
```
[1,1,0,1,1,1] → 3,   [1,0,1,1,0,1] → 2
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-from-each-index](v1-count-from-each-index/README.md) | Count from each index | `O(n²)` | `O(1)` | [▶ animation](v1-count-from-each-index/animation/index.html) |
| [v2-running-count](v2-running-count/README.md) | Running count | `O(n)` | `O(1)` | [▶ animation](v2-running-count/animation/index.html) |
