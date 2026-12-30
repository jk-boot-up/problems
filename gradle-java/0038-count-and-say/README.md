# 38. Count and Say

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-and-say/)

## Problem

`countAndSay(1) = "1"`; `countAndSay(n)` describes `countAndSay(n-1)` by saying, for each run of equal digits, the run length followed by the
digit. Return the `n`-th term.

**Example**
```
1 → "1",   2 → "11",   3 → "21",   4 → "1211",   5 → "111221"
```

**Constraints**
* `1 <= n <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-and-pattern-matching](v1-recursion-and-pattern-matching/README.md) | Recursion and pattern matching | `O(Lₙ)` | `O(Lₙ)` | [▶ animation](v1-recursion-and-pattern-matching/animation/index.html) |
| [v2-run-length-encoding](v2-run-length-encoding/README.md) | Run-length encoding | `O(L)` | `O(L)` | [▶ animation](v2-run-length-encoding/animation/index.html) |
