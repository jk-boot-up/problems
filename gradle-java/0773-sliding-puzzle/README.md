# 773. Sliding Puzzle

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-puzzle/)

## Problem

On a 2 × 3 board with the tiles 1 to 5 and the empty square 0, one move swaps 0 with a neighbour. Return the fewest moves to reach `[[1,2,3],[4,5,0]]`, or -1.

**Example**
```
[[1,2,3],[4,0,5]] → 1
[[1,2,3],[5,4,0]] → -1
[[4,1,2],[5,0,3]] → 5
```

**Constraints**
* a permutation of `0 … 5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-iterative-deepening-with-a-lower-bound](v1-iterative-deepening-with-a-lower-bound/README.md) | Iterative deepening with a lower bound | `O(b^d)` | `O(d)` | [▶ animation](v1-iterative-deepening-with-a-lower-bound/animation/index.html) |
| [v2-bfs-over-boards-as-text](v2-bfs-over-boards-as-text/README.md) | BFS over boards as text | `O((m · n)!)` | `O((m · n)!)` | [▶ animation](v2-bfs-over-boards-as-text/animation/index.html) |
