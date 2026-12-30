# 3161. Block Placement Queries

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Segment Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/block-placement-queries/)

## Problem

On a number line starting at 0, handle two kinds of query: `[1, x]` builds an obstacle at `x`; `[2, x, sz]` asks whether a block of size `sz` can be placed somewhere within
`[0, x]` without crossing an obstacle (touching is fine). Return the answers to the second kind.

**Example**
```
[[1,2],[2,3,3],[2,3,1],[2,2,2]]         → [false,true,true]
[[1,7],[2,7,6],[1,2],[2,7,5],[2,7,6]]   → [true,true,false]
```

**Constraints**
* `1 <= queries.length <= 1.5 * 10^5`, `x, sz <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-over-the-obstacles](v1-walk-over-the-obstacles/README.md) | Walk over the obstacles | `O(q²)` | `O(q)` | [▶ animation](v1-walk-over-the-obstacles/animation/index.html) |
| [v2-sorted-obstacles-with-a-tree-of-gaps](v2-sorted-obstacles-with-a-tree-of-gaps/README.md) | Sorted obstacles with a tree of gaps | `O(q log M)` | `O(M)` | [▶ animation](v2-sorted-obstacles-with-a-tree-of-gaps/animation/index.html) |
