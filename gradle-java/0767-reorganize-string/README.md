# 767. Reorganize String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reorganize-string/)

## Problem

Rearrange `s` so that no two adjacent characters are equal. Return any valid arrangement, or `""` if none exists.

**Example**
```
"aab"  → "aba"
"aaab" → ""
```

**Constraints**
* `1 <= s.length <= 500`, lower-case letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-heap-of-letters](v1-heap-of-letters/README.md) | Heap of letters | `O(n log 26)` | `O(1)` | [▶ animation](v1-heap-of-letters/animation/index.html) |
| [v2-fill-even-slots-then-odd](v2-fill-even-slots-then-odd/README.md) | Fill even slots, then odd | `O(n)` | `O(n)` | [▶ animation](v2-fill-even-slots-then-odd/animation/index.html) |
