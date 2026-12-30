# 652. Find Duplicate Subtrees

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-duplicate-subtrees/)

## Problem

Return one root for each kind of subtree that occurs at least twice (same structure and values).

**Example**
```
[1,2,3,4,null,2,4,null,null,4] → [[2,4],[4]]
[2,1,1]                        → [[1]]
[2,2,2,3,null,3,null]          → [[2,3],[3]]
```

**Constraints**
* up to `5000` nodes, `-200 <= val <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-serialize-every-subtree](v1-serialize-every-subtree/README.md) | Serialize every subtree | `O(n²)` | `O(n²)` | [▶ animation](v1-serialize-every-subtree/animation/index.html) |
| [v2-number-each-kind-of-subtree](v2-number-each-kind-of-subtree/README.md) | Number each kind of subtree | `O(n)` | `O(n)` | [▶ animation](v2-number-each-kind-of-subtree/animation/index.html) |
