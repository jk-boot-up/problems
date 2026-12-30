# 921. Minimum Add to Make Parentheses Valid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/)

## Problem

Return the fewest parentheses that must be inserted to make `s` valid.

**Example**
```
"())" → 1
"(((" → 3
```

**Constraints**
* `1 <= s.length <= 1000`, only `(` and `)`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-of-unmatched-brackets](v1-stack-of-unmatched-brackets/README.md) | Stack of unmatched brackets | `O(n)` | `O(n)` | [▶ animation](v1-stack-of-unmatched-brackets/animation/index.html) |
| [v2-balance-counter](v2-balance-counter/README.md) | Balance counter | `O(n)` | `O(1)` | [▶ animation](v2-balance-counter/animation/index.html) |
