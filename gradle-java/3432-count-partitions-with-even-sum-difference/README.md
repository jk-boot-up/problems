# 3432. Count Partitions with Even Sum Difference

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-partitions-with-even-sum-difference/)

## Problem

A partition index `i` (`0 <= i < n - 1`) splits `nums` into two non-empty parts. Return for how many of them the difference of both sums is even.

**Example**
```
[10,10,3,7,6] → 4
[1,2,2]       → 0
[2,4,6,8]     → 3
```

**Constraints**
* `2 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-both-sides](v1-add-up-both-sides/README.md) | Add up both sides | `O(n²)` | `O(1)` | [▶ animation](v1-add-up-both-sides/animation/index.html) |
| [v2-parity-of-the-total](v2-parity-of-the-total/README.md) | Parity of the total | `O(n)` | `O(1)` | [▶ animation](v2-parity-of-the-total/animation/index.html) |
