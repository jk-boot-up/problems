# 1202. Smallest String With Swaps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-string-with-swaps/)

## Problem

`pairs[i] = [a, b]` allows swapping the characters at positions `a` and `b`, any number of times. Return the smallest string (alphabetically) that can be reached.

**Example**
```
"dcab", [[0,3],[1,2]]       → "bacd"
"dcab", [[0,3],[1,2],[0,2]] → "abcd"
"cba",  [[0,1],[1,2]]       → "abc"
```

**Constraints**
* up to `10^5` characters and pairs

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dfs-groups-and-sorting](v1-dfs-groups-and-sorting/README.md) | DFS groups and sorting | `O(n log n + p)` | `O(n + p)` | [▶ animation](v1-dfs-groups-and-sorting/animation/index.html) |
| [v2-union-positions-sort-each-group](v2-union-positions-sort-each-group/README.md) | Union positions, sort each group | `O(n log n + p · α(n))` | `O(n)` | [▶ animation](v2-union-positions-sort-each-group/animation/index.html) |
