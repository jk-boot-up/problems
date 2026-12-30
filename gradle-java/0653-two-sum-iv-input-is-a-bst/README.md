# 653. Two Sum IV - Input is a BST

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/)

## Problem

Return `true` if two different nodes of the BST have values summing to `k`.

**Example**
```
root = [5,3,6,2,4,null,7], k = 9 → true,   k = 28 → false
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-partner-in-the-tree](v1-search-the-partner-in-the-tree/README.md) | Search the partner in the tree | `O(n · h)` | `O(h)` | [▶ animation](v1-search-the-partner-in-the-tree/animation/index.html) |
| [v2-dfs-with-a-seen-set](v2-dfs-with-a-seen-set/README.md) | DFS with a seen set | `O(n)` | `O(n)` | [▶ animation](v2-dfs-with-a-seen-set/animation/index.html) |
