# 91. Decode Ways

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/decode-ways/)

## Problem

Letters map to numbers `A=1 … Z=26`. Given a digit string `s`, return how many ways it can be decoded. `"06"` is not valid (no leading zeros).

**Example**
```
"12" → 2 ("AB", "L"),   "226" → 3,   "06" → 0
```

**Constraints**
* `1 <= s.length <= 100`; digits only.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-two-rolling-variables](v2-two-rolling-variables/README.md) | Two rolling variables | `O(n)` | `O(1)` | [▶ animation](v2-two-rolling-variables/animation/index.html) |
