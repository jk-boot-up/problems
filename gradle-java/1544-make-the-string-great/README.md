# 1544. Make The String Great

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-the-string-great/)

## Problem

A string is **good** if no two adjacent characters are the same letter in different cases (like `"aA"`). Repeatedly remove such adjacent
pairs and return the resulting string (possibly empty).

**Example**
```
"leEeetcode" → "leetcode"
"abBAcC"     → ""
"s"          → "s"
```

**Constraints**
* `1 <= s.length <= 100`, English letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-one-pair-after-the-other](v1-remove-one-pair-after-the-other/README.md) | Remove one pair after the other | `O(n²)` | `O(n)` | [▶ animation](v1-remove-one-pair-after-the-other/animation/index.html) |
| [v2-stack-of-letters](v2-stack-of-letters/README.md) | Stack of letters | `O(n)` | `O(n)` | [▶ animation](v2-stack-of-letters/animation/index.html) |
