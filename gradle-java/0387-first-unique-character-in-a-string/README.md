# 387. First Unique Character in a String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string/)

## Problem

Return the index of the first character of `s` that does not repeat, or `-1`.

**Example**
```
"leetcode" → 0,   "loveleetcode" → 2,   "aabb" → -1
```

**Constraints**
* `1 <= s.length <= 10^5`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-first-equals-last](v1-first-equals-last/README.md) | First equals last | `O(n²)` | `O(1)` | [▶ animation](v1-first-equals-last/animation/index.html) |
| [v2-counting-array](v2-counting-array/README.md) | Counting array | `O(n)` | `O(1)` | [▶ animation](v2-counting-array/animation/index.html) |
