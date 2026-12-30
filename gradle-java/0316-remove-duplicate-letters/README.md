# 316. Remove Duplicate Letters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicate-letters/)

## Problem

Remove duplicate letters from `s` so that every letter appears exactly once and the result is the smallest possible in alphabetical order.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 10^4`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-pick-the-best-first-letter](v1-pick-the-best-first-letter/README.md) | Pick the best first letter | `O(26 · n)` | `O(n)` | [▶ animation](v1-pick-the-best-first-letter/animation/index.html) |
| [v2-greedy-stack](v2-greedy-stack/README.md) | Greedy stack | `O(n)` | `O(1)` | [▶ animation](v2-greedy-stack/animation/index.html) |
