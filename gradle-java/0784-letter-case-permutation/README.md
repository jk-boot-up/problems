# 784. Letter Case Permutation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/letter-case-permutation/)

## Problem

Each letter of `s` may become lower or upper case. Return all possible strings in any order.

**Example**
```
"a1b2" → ["a1b2","a1B2","A1b2","A1B2"]
"3z4"  → ["3z4","3Z4"]
```

**Constraints**
* `1 <= s.length <= 12`, letters and digits

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-grow-a-list](v1-grow-a-list/README.md) | Grow a list | `O(n · 2^k)` | `O(n · 2^k)` | [▶ animation](v1-grow-a-list/animation/index.html) |
| [v2-backtracking-over-the-letters](v2-backtracking-over-the-letters/README.md) | Backtracking over the letters | `O(n · 2^k)` | `O(n)` | [▶ animation](v2-backtracking-over-the-letters/animation/index.html) |
