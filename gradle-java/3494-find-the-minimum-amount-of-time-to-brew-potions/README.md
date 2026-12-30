# 3494. Find the Minimum Amount of Time to Brew Potions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/)

## Problem

Wizard `i` needs `skill[i] * mana[j]` for potion `j`. Every potion goes through all wizards in order without waiting anywhere, and the potions are brewed in order. Return the smallest total time.

**Example**
```
skill = [1,5,2,4], mana = [5,1,4,2] → 110
skill = [1,1,1], mana = [1,1,1]     → 5
skill = [1,2,3,4], mana = [1,2]     → 21
```

**Constraints**
* `1 <= n, m <= 5000`, values up to `5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-finish-time-of-every-wizard](v1-finish-time-of-every-wizard/README.md) | Finish time of every wizard | `O(n · m)` | `O(n)` | [▶ animation](v1-finish-time-of-every-wizard/animation/index.html) |
| [v2-shortest-distance-between-starts](v2-shortest-distance-between-starts/README.md) | Shortest distance between starts | `O(n · m)` | `O(1)` | [▶ animation](v2-shortest-distance-between-starts/animation/index.html) |
