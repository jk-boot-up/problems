# 112. Path Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-sum/)

## Problem

Return `true` if the tree has a **root-to-leaf** path whose values add up to `targetSum`. A leaf has no children.

**Example 1**
```
Input:  root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22
Output: true   (5 → 4 → 11 → 2)
```

**Example 2**
```
Input:  root = [1,2,3], targetSum = 5
Output: false
```

**Constraints**
* `0 <= n <= 5000`; `-1000 <= Node.val, targetSum <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-with-sums](v1-stack-with-sums/README.md) | Stack with sums | `O(n)` | `O(n)` | [▶ animation](v1-stack-with-sums/animation/index.html) |
| [v2-recursive-dfs](v2-recursive-dfs/README.md) | Recursive DFS | `O(n)` | `O(h)` | [▶ animation](v2-recursive-dfs/animation/index.html) |
