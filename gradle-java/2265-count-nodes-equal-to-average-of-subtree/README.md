# 2265. Count Nodes Equal to Average of Subtree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/)

## Problem

Return how many nodes have a value equal to the average of all values in their subtree (rounded down, the node included).

**Example**
```
[4,8,5,0,1,null,6] → 5
[1]                → 1
```

**Constraints**
* `1 <= number of nodes <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compute-each-subtree-anew](v1-compute-each-subtree-anew/README.md) | Compute each subtree anew | `O(n · h)` | `O(h)` | [▶ animation](v1-compute-each-subtree-anew/animation/index.html) |
| [v2-sum-and-size-from-below](v2-sum-and-size-from-below/README.md) | Sum and size from below | `O(n)` | `O(h)` | [▶ animation](v2-sum-and-size-from-below/animation/index.html) |
