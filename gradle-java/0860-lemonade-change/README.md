# 860. Lemonade Change

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lemonade-change/)

## Problem

A lemonade costs $5. Customers pay in order with a $5, $10 or $20 bill, and you start without change. Return whether every customer can get the correct change.

**Example**
```
[5,5,5,10,20]  → true
[5,5,10,10,20] → false
```

**Constraints**
* `1 <= bills.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-both-kinds-of-change](v1-try-both-kinds-of-change/README.md) | Try both kinds of change | `O(2^n)` | `O(n)` | [▶ animation](v1-try-both-kinds-of-change/animation/index.html) |
| [v2-keep-the-fives](v2-keep-the-fives/README.md) | Keep the fives | `O(n)` | `O(1)` | [▶ animation](v2-keep-the-fives/animation/index.html) |
