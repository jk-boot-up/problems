# 1443. Minimum Time to Collect All Apples in a Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-collect-all-apples-in-a-tree/)

## Problem

A tree has the nodes `0 … n-1`; some hold an apple. Walking over an edge takes one second. Return the smallest time to collect all apples, beginning and ending at node 0.

**Example**
```
n = 7, [[0,1],[0,2],[1,4],[1,5],[2,3],[2,6]], apples at 2, 4, 5 → 8
the same tree with apples at 2, 5 → 6
no apples → 0
```

**Constraints**
* up to `10^5` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-ask-every-subtree](v1-ask-every-subtree/README.md) | Ask every subtree | `O(n)` | `O(n)` | [▶ animation](v1-ask-every-subtree/animation/index.html) |
| [v2-climb-up-from-each-apple](v2-climb-up-from-each-apple/README.md) | Climb up from each apple | `O(n)` | `O(n)` | [▶ animation](v2-climb-up-from-each-apple/animation/index.html) |
