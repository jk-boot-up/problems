# 1335. Minimum Difficulty of a Job Schedule

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difficulty-of-a-job-schedule/)

## Problem

Jobs must be done in order, with at least one job on each of `d` days. A day is as hard as its hardest job. Return the smallest sum over all days, or -1 if there are fewer jobs than days.

**Example**
```
[6,5,4,3,2,1], d = 2 → 7
[9,9,9], d = 4       → -1
[1,1,1], d = 3       → 3
```

**Constraints**
* `1 <= jobDifficulty.length <= 300`, `1 <= d <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoless-recursion](v1-memoless-recursion/README.md) | Memoless recursion | `O(C(n, d))` | `O(d)` | [▶ animation](v1-memoless-recursion/animation/index.html) |
| [v2-dp-over-the-last-day](v2-dp-over-the-last-day/README.md) | DP over the last day | `O(d · n²)` | `O(n)` | [▶ animation](v2-dp-over-the-last-day/animation/index.html) |
| [v3-dp-with-a-monotonic-stack](v3-dp-with-a-monotonic-stack/README.md) | DP with a monotonic stack | `O(n · d)` | `O(n)` | [▶ animation](v3-dp-with-a-monotonic-stack/animation/index.html) |
