# 495. Teemo Attacking

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/teemo-attacking/)

## Problem

An attack at second `t` poisons during `[t, t + duration - 1]`; a new attack restarts the timer. `timeSeries` is sorted. Return the total number of poisoned seconds.

**Example**
```
[1,4], duration = 2 → 4
[1,2], duration = 2 → 3
```

**Constraints**
* `1 <= timeSeries.length <= 10^4`, values up to `10^7`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-merge-intervals](v1-merge-intervals/README.md) | Merge intervals | `O(n)` | `O(1)` | [▶ animation](v1-merge-intervals/animation/index.html) |
| [v2-add-the-time-until-the-next-attack](v2-add-the-time-until-the-next-attack/README.md) | Add the time until the next attack | `O(n)` | `O(1)` | [▶ animation](v2-add-the-time-until-the-next-attack/animation/index.html) |
