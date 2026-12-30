# 925. Long Pressed Name

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/long-pressed-name/)

## Problem

While typing `name`, some keys may have been pressed too long, so that a character appears several times. Return whether `typed` can be the result.

**Example**
```
name = "alex", typed = "aaleex"   → true
name = "saeed", typed = "ssaaedd" → false
```

**Constraints**
* `1 <= name.length, typed.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-groups](v1-compare-groups/README.md) | Compare groups | `O(n + m)` | `O(n + m)` | [▶ animation](v1-compare-groups/animation/index.html) |
| [v2-match-or-repeat](v2-match-or-repeat/README.md) | Match or repeat | `O(n + m)` | `O(1)` | [▶ animation](v2-match-or-repeat/animation/index.html) |
