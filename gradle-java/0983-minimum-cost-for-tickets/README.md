# 983. Minimum Cost For Tickets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-for-tickets/)

## Problem

You travel on the given `days` of a year (1 to 365, increasing). A 1-day, 7-day and 30-day pass cost `costs[0]`, `costs[1]` and `costs[2]`. Return the minimum cost to cover all days.

**Example**
```
days = [1,4,6,7,8,20], costs = [2,7,15]                  → 11
days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15]    → 17
```

**Constraints**
* `1 <= days.length <= 365`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-over-the-next-pass](v1-recursion-over-the-next-pass/README.md) | Recursion over the next pass | `O(3^n)` | `O(n)` | [▶ animation](v1-recursion-over-the-next-pass/animation/index.html) |
| [v2-dp-over-travel-days](v2-dp-over-travel-days/README.md) | DP over travel days | `O(n)` | `O(n)` | [▶ animation](v2-dp-over-travel-days/animation/index.html) |
