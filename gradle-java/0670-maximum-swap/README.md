# 670. Maximum Swap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-swap/)

## Problem

Swap two digits of `num` at most once to get the largest possible number.

**Example**
```
2736 → 7236
9973 → 9973
```

**Constraints**
* `0 <= num <= 10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-swaps](v1-try-all-swaps/README.md) | Try all swaps | `O(n³)` | `O(n)` | [▶ animation](v1-try-all-swaps/animation/index.html) |
| [v2-last-position-of-each-digit](v2-last-position-of-each-digit/README.md) | Last position of each digit | `O(n)` | `O(n)` | [▶ animation](v2-last-position-of-each-digit/animation/index.html) |
