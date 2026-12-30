# 401. Binary Watch

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-watch/)

## Problem

A binary watch shows the hour (0–11) with 4 lamps and the minute (0–59) with 6 lamps. Return all times with exactly `turnedOn` lamps on, in any order. The hour has no leading zero, the minute always two digits.

**Example**
```
turnedOn = 1 → ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
turnedOn = 9 → []
```

**Constraints**
* `0 <= turnedOn <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-choose-the-lamps](v1-choose-the-lamps/README.md) | Choose the lamps | `O(1)` | `O(1)` | [▶ animation](v1-choose-the-lamps/animation/index.html) |
| [v2-test-every-time](v2-test-every-time/README.md) | Test every time | `O(1)` | `O(1)` | [▶ animation](v2-test-every-time/animation/index.html) |
