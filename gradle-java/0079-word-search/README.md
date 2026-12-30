# 79. Word Search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-search/)

## Problem

Given an `m × n` grid of letters and a `word`, return `true` if the word can be traced through **adjacent** cells (horizontally or
vertically), using each cell at most once.

**Example**
```
Input:  board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
        word = "ABCCED" → true,  "SEE" → true,  "ABCB" → false
```

**Constraints**
* `1 <= m, n <= 6`; `1 <= word.length <= 15`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-all-paths-at-the-same-time](v1-extend-all-paths-at-the-same-time/README.md) | Extend all paths at the same time | `O(m · n · 3^L)` | `O(m · n · 3^L)` | [▶ animation](v1-extend-all-paths-at-the-same-time/animation/index.html) |
| [v2-dfs-backtracking](v2-dfs-backtracking/README.md) | DFS backtracking | `O(m·n·3^L)` | `O(L)` | [▶ animation](v2-dfs-backtracking/animation/index.html) |
