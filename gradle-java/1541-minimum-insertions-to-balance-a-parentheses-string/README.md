# 1541. Minimum Insertions to Balance a Parentheses String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/)

## Problem

Each `(` must be closed by two consecutive `))`. Return the smallest number of brackets that must be inserted to make `s` balanced.

**Example**
```
"(()))"  → 1
"())"    → 0
"))())(" → 3
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-of-open-brackets](v1-stack-of-open-brackets/README.md) | Stack of open brackets | `O(n)` | `O(n)` | [▶ animation](v1-stack-of-open-brackets/animation/index.html) |
| [v2-count-the-missing-brackets](v2-count-the-missing-brackets/README.md) | Count the missing brackets | `O(n)` | `O(1)` | [▶ animation](v2-count-the-missing-brackets/animation/index.html) |
