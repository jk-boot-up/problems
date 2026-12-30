# 780. Reaching Points

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reaching-points/)

## Problem

From `(x, y)` you may go to `(x + y, y)` or `(x, x + y)`. Return whether `(tx, ty)` can be reached from `(sx, sy)`.

**Example**
```
(1,1) → (3,5): true
(1,1) → (2,2): false
(1,1) → (1,1): true
```

**Constraints**
* `1 <= sx, sy, tx, ty <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-forwards](v1-search-forwards/README.md) | Search forwards | `O(2^(tx + ty))` | `O(tx + ty)` | [▶ animation](v1-search-forwards/animation/index.html) |
| [v2-subtract-one-step-at-a-time](v2-subtract-one-step-at-a-time/README.md) | Subtract one step at a time | `O(max(tx, ty))` | `O(1)` | [▶ animation](v2-subtract-one-step-at-a-time/animation/index.html) |
| [v3-go-backwards-with-modulo](v3-go-backwards-with-modulo/README.md) | Go backwards with modulo | `O(log max(tx, ty))` | `O(1)` | [▶ animation](v3-go-backwards-with-modulo/animation/index.html) |
