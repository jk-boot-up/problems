# 1652. Defuse the Bomb

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/defuse-the-bomb/)

## Problem

Replace every number of a circular array at the same time: by the sum of the next `k` numbers if `k > 0`, of the previous `-k` numbers if `k < 0`, and by 0 if `k == 0`.

**Example**
```
[5,7,1,4], k = 3  → [12,10,16,13]
[1,2,3,4], k = 0  → [0,0,0,0]
[2,4,9,3], k = -2 → [12,5,6,13]
```

**Constraints**
* `1 <= n <= 100`, `|k| < n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-every-window](v1-add-up-every-window/README.md) | Add up every window | `O(n · |k|)` | `O(n)` | [▶ animation](v1-add-up-every-window/animation/index.html) |
| [v2-circular-window](v2-circular-window/README.md) | Circular window | `O(n)` | `O(n)` | [▶ animation](v2-circular-window/animation/index.html) |
