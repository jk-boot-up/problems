# 1328. Break a Palindrome

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/break-a-palindrome/)

## Problem

Replace exactly one character of a palindrome so that it is no palindrome any more and is as small as possible (alphabetically). Return it, or `""` if that is impossible.

**Example**
```
"abccba" → "aaccba"
"a"      → ""
```

**Constraints**
* `1 <= palindrome.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-replacement](v1-try-every-replacement/README.md) | Try every replacement | `O(n²)` | `O(n)` | [▶ animation](v1-try-every-replacement/animation/index.html) |
| [v2-first-letter-that-is-not-a](v2-first-letter-that-is-not-a/README.md) | First letter that is not a | `O(n)` | `O(n)` | [▶ animation](v2-first-letter-that-is-not-a/animation/index.html) |
