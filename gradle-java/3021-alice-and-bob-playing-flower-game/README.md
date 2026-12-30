# 3021. Alice and Bob Playing Flower Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alice-and-bob-playing-flower-game/)

## Problem

Between two players on a circle there are `x` flowers on one side and `y` on the other. Alice begins; in turns, each takes one flower from either side. Whoever takes the last flower wins. Count the pairs `(x, y)` with `1 <= x <= n`, `1 <= y <= m` for which Alice wins.

**Example**
```
n = 3, m = 2 → 3   ((1,2), (2,1), (3,2))
n = 1, m = 1 → 0
```

**Constraints**
* `1 <= n, m <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(n · m)` | `O(1)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-odd-total](v2-odd-total/README.md) | Odd total | `O(1)` | `O(1)` | [▶ animation](v2-odd-total/animation/index.html) |
