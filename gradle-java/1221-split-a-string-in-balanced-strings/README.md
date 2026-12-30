# 1221. Split a String in Balanced Strings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-a-string-in-balanced-strings/)

## Problem

The balanced string `s` has equally many `L` and `R`. Split it into as many balanced parts as possible and return their number.

**Example**
```
"RLRRLLRLRL" → 4   (RL, RRLL, RL, RL)
"RLRRRLLRLL" → 2   (RL, RRRLLRLL)
"LLLLRRRR"   → 1
```

**Constraints**
* `2 <= s.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-of-open-letters](v1-stack-of-open-letters/README.md) | Stack of open letters | `O(n)` | `O(n)` | [▶ animation](v1-stack-of-open-letters/animation/index.html) |
| [v2-cut-at-every-zero](v2-cut-at-every-zero/README.md) | Cut at every zero | `O(n)` | `O(1)` | [▶ animation](v2-cut-at-every-zero/animation/index.html) |
