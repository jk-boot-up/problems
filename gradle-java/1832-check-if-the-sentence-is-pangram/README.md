# 1832. Check if the Sentence Is Pangram

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-the-sentence-is-pangram/)

## Problem

Return whether `sentence` contains every letter from `a` to `z` at least once.

**Example**
```
"thequickbrownfoxjumpsoverthelazydog" → true
"leetcode"                            → false
```

**Constraints**
* `1 <= sentence.length <= 1000`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-each-letter](v1-search-each-letter/README.md) | Search each letter | `O(26 · n)` | `O(1)` | [▶ animation](v1-search-each-letter/animation/index.html) |
| [v2-one-bit-per-letter](v2-one-bit-per-letter/README.md) | One bit per letter | `O(n)` | `O(1)` | [▶ animation](v2-one-bit-per-letter/animation/index.html) |
