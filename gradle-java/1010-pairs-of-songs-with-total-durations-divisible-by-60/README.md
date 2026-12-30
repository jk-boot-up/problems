# 1010. Pairs of Songs With Total Durations Divisible by 60

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)

## Problem

Return the number of pairs `i < j` for which `time[i] + time[j]` is divisible by 60.

**Example**
```
[30,20,150,100,40] → 3
[60,60,60]         → 3
```

**Constraints**
* `1 <= time.length <= 6 * 10^4`, `1 <= time[i] <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-all-pairs](v1-check-all-pairs/README.md) | Check all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-check-all-pairs/animation/index.html) |
| [v2-count-remainders](v2-count-remainders/README.md) | Count remainders | `O(n)` | `O(1)` | [▶ animation](v2-count-remainders/animation/index.html) |
