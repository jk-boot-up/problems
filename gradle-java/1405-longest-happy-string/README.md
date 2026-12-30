# 1405. Longest Happy String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-happy-string/)

## Problem

A string is **happy** if it uses only `'a'`, `'b'`, `'c'`, never contains `"aaa"`, `"bbb"` or `"ccc"`, and uses at most `a`, `b`, `c`
copies of each letter. Return any longest happy string (`""` if none).

**Example**
```
a = 1, b = 1, c = 7 → "ccaccbcc"  (length 8)
a = 7, b = 1, c = 0 → "aabaa"     (length 5)
```

**Constraints**
* `0 <= a, b, c <= 100`, `a + b + c > 0`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-heap-of-letters](v1-heap-of-letters/README.md) | Heap of letters | `O(a + b + c)` | `O(1)` | [▶ animation](v1-heap-of-letters/animation/index.html) |
| [v2-greedy-by-remaining-count](v2-greedy-by-remaining-count/README.md) | Greedy by remaining count | `O(a + b + c)` | `O(1)` | [▶ animation](v2-greedy-by-remaining-count/animation/index.html) |
