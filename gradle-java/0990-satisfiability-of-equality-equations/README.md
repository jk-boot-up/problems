# 990. Satisfiability of Equality Equations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/satisfiability-of-equality-equations/)

## Problem

Each equation is `"x==y"` or `"x!=y"` with single letters. Return whether numbers can be assigned to the letters so that all equations hold.

**Example**
```
["a==b","b!=a"] → false
["b==a","a==b"] → true
```

**Constraints**
* `1 <= equations.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-color-the-groups](v1-color-the-groups/README.md) | Color the groups | `O(n)` | `O(n)` | [▶ animation](v1-color-the-groups/animation/index.html) |
| [v2-join-equals-then-check](v2-join-equals-then-check/README.md) | Join equals, then check | `O(n)` | `O(1)` | [▶ animation](v2-join-equals-then-check/animation/index.html) |
