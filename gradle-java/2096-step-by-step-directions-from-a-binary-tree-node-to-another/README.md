# 2096. Step-By-Step Directions From a Binary Tree Node to Another

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/)

## Problem

Return the shortest way from the node `startValue` to the node `destValue` as a string of `L` (left child), `R` (right child) and `U` (parent). All values are different.

**Example**
```
[5,1,2,3,null,6,4], 3 → 6 : "UURL"
[2,1], 2 → 1              : "L"
```

**Constraints**
* `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-with-parent-links](v1-search-with-parent-links/README.md) | Search with parent links | `O(n)` | `O(n)` | [▶ animation](v1-search-with-parent-links/animation/index.html) |
| [v2-cut-the-common-beginning](v2-cut-the-common-beginning/README.md) | Cut the common beginning | `O(n)` | `O(n)` | [▶ animation](v2-cut-the-common-beginning/animation/index.html) |
