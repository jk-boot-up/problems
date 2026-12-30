# 2246. Longest Path With Different Adjacent Characters

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/)

## Problem

A tree with root 0 is given by `parent`; `s[i]` is the letter of node `i`. Return the number of nodes on the longest path on which neighbouring nodes have different letters.

**Example**
```
parent = [-1,0,0,1,1,2], s = "abacbe" → 3
parent = [-1,0,0,0], s = "aabc"       → 3
```

**Constraints**
* up to `10^5` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-first-search](v1-depth-first-search/README.md) | Depth-first search | `O(n)` | `O(n)` | [▶ animation](v1-depth-first-search/animation/index.html) |
| [v2-peel-off-the-leaves](v2-peel-off-the-leaves/README.md) | Peel off the leaves | `O(n)` | `O(n)` | [▶ animation](v2-peel-off-the-leaves/animation/index.html) |
