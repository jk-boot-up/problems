# 1743. Restore the Array From Adjacent Pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/)

## Problem

Every pair of neighbours of a forgotten array of `n` unique numbers is given in `adjacentPairs`, in any order and direction. Return the array (either direction is accepted).

**Example**
```
[[2,1],[3,4],[3,2]]     → [1,2,3,4]
[[4,-2],[1,4],[-3,1]]   → [-2,4,1,-3]
```

**Constraints**
* `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-grow-the-chain-from-the-middle](v1-grow-the-chain-from-the-middle/README.md) | Grow the chain from the middle | `O(n²)` | `O(n)` | [▶ animation](v1-grow-the-chain-from-the-middle/animation/index.html) |
| [v2-walk-from-an-end](v2-walk-from-an-end/README.md) | Walk from an end | `O(n)` | `O(n)` | [▶ animation](v2-walk-from-an-end/animation/index.html) |
