# 1653. Minimum Deletions to Make String Balanced

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/)

## Problem

A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-border](v1-try-every-border/README.md) | Try every border | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-border/animation/index.html) |
| [v2-prefix-and-suffix-counts](v2-prefix-and-suffix-counts/README.md) | Prefix and suffix counts | `O(n)` | `O(n)` | [▶ animation](v2-prefix-and-suffix-counts/animation/index.html) |
| [v3-delete-this-a-or-all-b-before-it](v3-delete-this-a-or-all-b-before-it/README.md) | Delete this a, or all b before it | `O(n)` | `O(1)` | [▶ animation](v3-delete-this-a-or-all-b-before-it/animation/index.html) |
