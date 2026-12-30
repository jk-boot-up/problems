# 2327. Number of People Aware of a Secret

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-people-aware-of-a-secret/)

## Problem

One person learns a secret on day 1. Everybody who learned it shares it with one new person per day, starting `delay` days later, and forgets it after `forget` days (no sharing on that day). Return how many know it at the end of day `n`, modulo `10^9 + 7`.

**Example**
```
n = 6, delay = 2, forget = 4 → 5
n = 4, delay = 1, forget = 3 → 6
```

**Constraints**
* `2 <= n <= 1000`, `1 <= delay < forget <= n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-distribute-into-the-future](v1-distribute-into-the-future/README.md) | Distribute into the future | `O(n · (forget - delay))` | `O(n)` | [▶ animation](v1-distribute-into-the-future/animation/index.html) |
| [v2-running-number-of-sharers](v2-running-number-of-sharers/README.md) | Running number of sharers | `O(n)` | `O(n)` | [▶ animation](v2-running-number-of-sharers/animation/index.html) |
