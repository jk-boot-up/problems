# 2058. Find the Minimum and Maximum Number of Nodes Between Critical Points

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/)

## Problem

A node is critical if it has both neighbours and is strictly larger or strictly smaller than both. Return `[smallest, largest]` distance between two critical points, or `[-1, -1]` if there are fewer than two.

**Example**
```
[3,1]               → [-1,-1]
[5,3,1,2,5,1,2]     → [1,3]
[1,3,2,2,3,2,2,2,7] → [3,3]
```

**Constraints**
* `2 <= nodes <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-all-positions](v1-collect-all-positions/README.md) | Collect all positions | `O(n)` | `O(n)` | [▶ animation](v1-collect-all-positions/animation/index.html) |
| [v2-first-last-and-previous-point](v2-first-last-and-previous-point/README.md) | First, last and previous point | `O(n)` | `O(1)` | [▶ animation](v2-first-last-and-previous-point/animation/index.html) |
