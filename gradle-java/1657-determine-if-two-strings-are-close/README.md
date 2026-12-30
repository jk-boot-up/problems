# 1657. Determine if Two Strings Are Close

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/determine-if-two-strings-are-close/)

## Problem

Two strings are **close** if one can become the other using (1) swaps of any two characters and (2) transforming every occurrence of one
existing letter into another existing letter and vice versa. Return `true` if `word1` and `word2` are close.

**Example**
```
"abc", "bca" → true,   "a", "aa" → false,   "cabbba", "abbccc" → true
```

**Constraints**
* `1 <= length <= 10^5`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-pair-up-the-counts](v1-pair-up-the-counts/README.md) | Pair up the counts | `O(n)` | `O(1)` | [▶ animation](v1-pair-up-the-counts/animation/index.html) |
| [v2-letter-set-sorted-counts](v2-letter-set-sorted-counts/README.md) | Letter set + sorted counts | `O(n)` | `O(1)` | [▶ animation](v2-letter-set-sorted-counts/animation/index.html) |
