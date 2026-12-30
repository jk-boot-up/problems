# 1344. Angle Between Hands of a Clock

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/angle-between-hands-of-a-clock/)

## Problem

Given `hour` (1–12) and `minutes` (0–59), return the smaller angle in degrees between the hour and minute hands.

**Example**
```
hour = 12, minutes = 30 → 165
hour = 3,  minutes = 30 → 75
hour = 3,  minutes = 15 → 7.5
```

**Constraints**
* answers within `10^-5` are accepted

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-move-the-clock-minute-by-minute](v1-move-the-clock-minute-by-minute/README.md) | Move the clock minute by minute | `O(1)` | `O(1)` | [▶ animation](v1-move-the-clock-minute-by-minute/animation/index.html) |
| [v2-position-of-each-hand](v2-position-of-each-hand/README.md) | Position of each hand | `O(1)` | `O(1)` | [▶ animation](v2-position-of-each-hand/animation/index.html) |
