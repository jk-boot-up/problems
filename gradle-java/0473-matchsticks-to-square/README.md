# 473. Matchsticks to Square

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/matchsticks-to-square/)

## Problem

All matchsticks must be used exactly once, without breaking, to form one square. Return whether this is possible.

**Example**
```
[1,1,2,2,2] → true
[3,3,3,3,4] → false
```

**Constraints**
* `1 <= n <= 15`, lengths up to `10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-a-side-for-each-stick](v1-try-a-side-for-each-stick/README.md) | Try a side for each stick | `O(4^n)` | `O(n)` | [▶ animation](v1-try-a-side-for-each-stick/animation/index.html) |
| [v2-dp-over-used-sticks](v2-dp-over-used-sticks/README.md) | DP over used sticks | `O(n · 2^n)` | `O(2^n)` | [▶ animation](v2-dp-over-used-sticks/animation/index.html) |
