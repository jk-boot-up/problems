# 2434. Using a Robot to Print the Lexicographically Smallest String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/using-a-robot-to-print-the-lexicographically-smallest-string/)

## Problem

A robot holds an empty string `t`. It can take the first character of `s` and append it to `t`, or take the last character of `t` and write it on paper. Continue until both are empty. Return the smallest string (alphabetically) that can be written.

**Example**
```
"zza"  → "azz"
"bac"  → "abc"
"bdda" → "addb"
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rescan-the-rest-every-time](v1-rescan-the-rest-every-time/README.md) | Rescan the rest every time | `O(n²)` | `O(n)` | [▶ animation](v1-rescan-the-rest-every-time/animation/index.html) |
| [v2-stack-and-smallest-letter-ahead](v2-stack-and-smallest-letter-ahead/README.md) | Stack and smallest letter ahead | `O(n + 26)` | `O(n)` | [▶ animation](v2-stack-and-smallest-letter-ahead/animation/index.html) |
