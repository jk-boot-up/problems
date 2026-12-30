# 1963. Minimum Number of Swaps to Make the String Balanced

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/)

## Problem

`s` has as many `[` as `]`. You may swap any two characters. Return the minimum number of swaps to make it balanced.

**Example**
```
"][]["   → 1
"]]][[[" → 2
"[]"     → 0
```

**Constraints**
* `2 <= n <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-perform-the-swaps](v1-perform-the-swaps/README.md) | Perform the swaps | `O(n)` | `O(n)` | [▶ animation](v1-perform-the-swaps/animation/index.html) |
| [v2-count-unmatched-brackets](v2-count-unmatched-brackets/README.md) | Count unmatched brackets | `O(n)` | `O(1)` | [▶ animation](v2-count-unmatched-brackets/animation/index.html) |
