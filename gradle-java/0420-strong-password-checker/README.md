# 420. Strong Password Checker

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/strong-password-checker/)

## Problem

A strong password has 6 to 20 characters, at least one lower-case letter, one upper-case letter and one digit, and no three equal characters in a row. One step inserts, deletes or replaces a character. Return the fewest steps that make `password` strong.

**Example**
```
"a"        → 5
"aA1"      → 3
"1337C0d3" → 0
```

**Constraints**
* `1 <= password.length <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-delete-one-by-one-from-a-heap](v1-delete-one-by-one-from-a-heap/README.md) | Delete one by one from a heap | `O(n log n)` | `O(n)` | [▶ animation](v1-delete-one-by-one-from-a-heap/animation/index.html) |
| [v2-combine-the-three-rules](v2-combine-the-three-rules/README.md) | Combine the three rules | `O(n)` | `O(n)` | [▶ animation](v2-combine-the-three-rules/animation/index.html) |
