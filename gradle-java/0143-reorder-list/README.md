# 143. Reorder List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reorder-list/)

## Problem

Reorder `L0 → L1 → … → Ln` into `L0 → Ln → L1 → Ln-1 → L2 → …` in place (re-link nodes, do not change values).

**Example**
```
1 → 2 → 3 → 4       becomes 1 → 4 → 2 → 3
1 → 2 → 3 → 4 → 5   becomes 1 → 5 → 2 → 4 → 3
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-nodes-in-an-array](v1-nodes-in-an-array/README.md) | Nodes in an array | `O(n)` | `O(n)` | [▶ animation](v1-nodes-in-an-array/animation/index.html) |
| [v2-split-reverse-merge](v2-split-reverse-merge/README.md) | Split, reverse, merge | `O(n)` | `O(1)` | [▶ animation](v2-split-reverse-merge/animation/index.html) |
