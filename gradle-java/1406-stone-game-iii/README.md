# 1406. Stone Game III

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game-iii/)

## Problem

Stones with values (also negative ones) lie in a row. Alice and Bob take turns, Alice first; each takes 1, 2 or 3 stones from the front. Both play as well as possible. Return `"Alice"`, `"Bob"` or `"Tie"`.

**Example**
```
[1,2,3,7]  → "Bob"
[1,2,3,-9] → "Alice"
[1,2,3,6]  → "Tie"
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-recursion](v1-plain-recursion/README.md) | Plain recursion | `O(3^n)` | `O(n)` | [▶ animation](v1-plain-recursion/animation/index.html) |
| [v2-best-lead-from-the-end](v2-best-lead-from-the-end/README.md) | Best lead from the end | `O(n)` | `O(1)` | [▶ animation](v2-best-lead-from-the-end/animation/index.html) |
