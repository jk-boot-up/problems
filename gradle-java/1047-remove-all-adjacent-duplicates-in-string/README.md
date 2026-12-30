# 1047. Remove All Adjacent Duplicates In String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/)

## Problem

Repeatedly remove two adjacent equal letters from `s` until no such pair remains. Return the final string (it is unique).

**Example**
```
"abbaca" → "ca",   "azxxzy" → "ay"
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-delete-pairs-repeatedly](v1-delete-pairs-repeatedly/README.md) | Delete pairs repeatedly | `O(n²)` | `O(n)` | [▶ animation](v1-delete-pairs-repeatedly/animation/index.html) |
| [v2-stack-via-stringbuilder](v2-stack-via-stringbuilder/README.md) | Stack via StringBuilder | `O(n)` | `O(n)` | [▶ animation](v2-stack-via-stringbuilder/animation/index.html) |
