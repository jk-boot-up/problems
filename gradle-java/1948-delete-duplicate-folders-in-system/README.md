# 1948. Delete Duplicate Folders in System

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-duplicate-folders-in-system/)

## Problem

Each path is a list of folder names from the root. Two folders are identical if they contain the same non-empty set of identical subfolders (their own names do not matter). All identical folders are marked together with their subfolders and then deleted once. Return the remaining paths in any order.

**Example**
```
[[a],[c],[d],[a,b],[c,b],[d,a]] → [[d],[d,a]]
[[a,b],[c,d],[c],[a]]           → all four paths
```

**Constraints**
* up to `2 * 10^4` paths, each parent folder is also given

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-write-out-whole-subtrees](v1-write-out-whole-subtrees/README.md) | Write out whole subtrees | `O(L²)` | `O(L²)` | [▶ animation](v1-write-out-whole-subtrees/animation/index.html) |
| [v2-number-the-shapes](v2-number-the-shapes/README.md) | Number the shapes | `O(L log L)` | `O(L)` | [▶ animation](v2-number-the-shapes/animation/index.html) |
