# 3174. Clear Digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/clear-digits/)

## Problem

Repeatedly delete the first digit together with the closest non-digit on its left, until no digit is left. Return the result.

**Example**
```
"abc"  → "abc"
"cb34" → ""
```

**Constraints**
* `1 <= s.length <= 100`; every digit has a partner

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-delete-step-by-step](v1-delete-step-by-step/README.md) | Delete step by step | `O(n²)` | `O(n)` | [▶ animation](v1-delete-step-by-step/animation/index.html) |
| [v2-digits-pop-letters](v2-digits-pop-letters/README.md) | Digits pop letters | `O(n)` | `O(n)` | [▶ animation](v2-digits-pop-letters/animation/index.html) |
