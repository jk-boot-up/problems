# 3067. Count Pairs of Connectable Servers in a Weighted Tree Network

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/)

## Problem

A tree connects the servers `0 … n-1` with weighted edges. Two servers `a < b`, both different from `c`, are connectable through `c` if their distances to `c` are divisible by `signalSpeed` and their ways to `c` share no edge. Return the number of such pairs for each `c`.

**Example**
```
[[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], speed = 1 → [0,4,6,6,4,0]
[[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], speed = 3 → [2,0,0,0,0,0,2]
```

**Constraints**
* `2 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-distances-between-all-servers](v1-distances-between-all-servers/README.md) | Distances between all servers | `O(n³)` | `O(n²)` | [▶ animation](v1-distances-between-all-servers/animation/index.html) |
| [v2-branch-by-branch](v2-branch-by-branch/README.md) | Branch by branch | `O(n²)` | `O(n)` | [▶ animation](v2-branch-by-branch/animation/index.html) |
