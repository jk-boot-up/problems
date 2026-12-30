# 1647. Minimum Deletions to Make Character Frequencies Unique

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-character-frequencies-unique/)

## Problem

Delete as few characters as possible so that no two different letters have the same frequency. Return the number of deletions.

**Example**
```
"aab"      → 0
"aaabbbcc" → 2
"ceabaacb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-set-of-used-frequencies](v1-set-of-used-frequencies/README.md) | Set of used frequencies | `O(n)` | `O(1)` | [▶ animation](v1-set-of-used-frequencies/animation/index.html) |
| [v2-sorted-frequencies-with-a-limit](v2-sorted-frequencies-with-a-limit/README.md) | Sorted frequencies with a limit | `O(n)` | `O(1)` | [▶ animation](v2-sorted-frequencies-with-a-limit/animation/index.html) |
