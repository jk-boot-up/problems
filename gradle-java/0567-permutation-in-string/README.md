# 567. Permutation in String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutation-in-string/)

## Problem

Return `true` if `s2` contains a permutation of `s1` as a substring.

**Example**
```
s1 = "ab", s2 = "eidbaooo" → true ("ba"),   s1 = "ab", s2 = "eidboaoo" → false
```

**Constraints**
* `1 <= s1.length, s2.length <= 10^4`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-found-letters](v1-remove-found-letters/README.md) | Remove found letters | `O(n · m²)` | `O(m)` | [▶ animation](v1-remove-found-letters/animation/index.html) |
| [v2-fixed-window-with-counts](v2-fixed-window-with-counts/README.md) | Fixed window with counts | `O(n)` | `O(1)` | [▶ animation](v2-fixed-window-with-counts/animation/index.html) |
