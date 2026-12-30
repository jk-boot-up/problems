# 126. Word Ladder II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-ladder-ii/)

## Problem

Return **all** shortest transformation sequences from `beginWord` to `endWord`, changing one letter at a time, where every word after the first must be in `wordList`.

**Example**
```
hit → cog, [hot,dot,dog,lot,log,cog] → [[hit,hot,dot,dog,cog],[hit,hot,lot,log,cog]]
hit → cog, [hot,dot,dog,lot,log]     → []
```

**Constraints**
* word length up to `5`, up to `500` distinct words

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-bfs-over-whole-paths](v1-bfs-over-whole-paths/README.md) | BFS over whole paths | `O(P · N · L)` | `O(P · N)` | [▶ animation](v1-bfs-over-whole-paths/animation/index.html) |
| [v2-bfs-distances-then-backtrack](v2-bfs-distances-then-backtrack/README.md) | BFS distances, then backtrack | `O(N · L · 26 + P)` | `O(N · L)` | [▶ animation](v2-bfs-distances-then-backtrack/animation/index.html) |
