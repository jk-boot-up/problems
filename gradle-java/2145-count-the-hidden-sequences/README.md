# 2145. Count the Hidden Sequences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-hidden-sequences/)

## Problem

`differences[i]` is the difference between neighbouring elements `i + 1` and `i` of a hidden sequence. All its elements lie in `[lower, upper]`. Return how many sequences are possible.

**Example**
```
[1,-3,4], lower = 1, upper = 6       → 2
[3,-4,5,1,-2], lower = -4, upper = 5 → 4
[4,-7,2], lower = 3, upper = 6       → 0
```

**Constraints**
* `1 <= differences.length <= 10^5`, values up to `10^5` in absolute value

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-first-value](v1-try-every-first-value/README.md) | Try every first value | `O(n · (upper - lower))` | `O(1)` | [▶ animation](v1-try-every-first-value/animation/index.html) |
| [v2-width-of-the-sequence](v2-width-of-the-sequence/README.md) | Width of the sequence | `O(n)` | `O(1)` | [▶ animation](v2-width-of-the-sequence/animation/index.html) |
