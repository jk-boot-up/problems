# 2390. Removing Stars From a String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/removing-stars-from-a-string/)

## Problem

Each `*` in `s` removes itself and the closest non-star character to its left. Return the string after all stars are processed (the input
always allows this).

**Example**
```
"leet**cod*e" → "lecoe",   "erase*****" → ""
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-via-stringbuilder](v1-stack-via-stringbuilder/README.md) | Stack via StringBuilder | `O(n)` | `O(n)` | [▶ animation](v1-stack-via-stringbuilder/animation/index.html) |
| [v2-read-from-the-end](v2-read-from-the-end/README.md) | Read from the end | `O(n)` | `O(n)` | [▶ animation](v2-read-from-the-end/animation/index.html) |
