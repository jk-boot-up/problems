# 2696. Minimum String Length After Removing Substrings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-string-length-after-removing-substrings/)

## Problem

In one operation, remove any occurrence of `"AB"` or `"CD"` from the string; the rest is joined again. Return the smallest possible length.

**Example**
```
"ABFCACDB" → 2
"ACBBD"    → 5
```

**Constraints**
* up to `100` uppercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-replace-again-and-again](v1-replace-again-and-again/README.md) | Replace again and again | `O(n²)` | `O(n)` | [▶ animation](v1-replace-again-and-again/animation/index.html) |
| [v2-stack](v2-stack/README.md) | Stack | `O(n)` | `O(n)` | [▶ animation](v2-stack/animation/index.html) |
