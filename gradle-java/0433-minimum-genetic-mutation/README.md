# 433. Minimum Genetic Mutation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-genetic-mutation/)

## Problem

A gene is an 8-character string over `A, C, G, T`. A mutation changes one character, and every intermediate gene must be in `bank`.
Return the minimum number of mutations from `startGene` to `endGene`, or `-1` if impossible. `startGene` may not be in the bank.

**Example**
```
Input:  startGene = "AACCGGTT", endGene = "AAACGGTA", bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]
Output: 2
```

**Constraints**
* `0 <= bank.length <= 10`; all strings have length 8.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-ways](v1-try-all-ways/README.md) | Try all ways | `O(B! · L)` | `O(B)` | [▶ animation](v1-try-all-ways/animation/index.html) |
| [v2-bfs-over-gene-strings](v2-bfs-over-gene-strings/README.md) | BFS over gene strings | `O(B·L·4)` | `O(B)` | [▶ animation](v2-bfs-over-gene-strings/animation/index.html) |
