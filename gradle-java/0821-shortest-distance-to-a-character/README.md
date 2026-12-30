# 821. Shortest Distance to a Character

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-distance-to-a-character/)

## Problem

For each index of `s`, return the distance to the closest occurrence of the character `c`, which occurs at least once.

**Example**
```
"loveleetcode", 'e' → [3,2,1,0,1,0,0,1,2,2,1,0]
"aaab", 'b'         → [3,2,1,0]
```

**Constraints**
* `1 <= s.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-each-index](v1-search-from-each-index/README.md) | Search from each index | `O(n²)` | `O(1)` | [▶ animation](v1-search-from-each-index/animation/index.html) |
| [v2-two-passes](v2-two-passes/README.md) | Two passes | `O(n)` | `O(1)` | [▶ animation](v2-two-passes/animation/index.html) |
