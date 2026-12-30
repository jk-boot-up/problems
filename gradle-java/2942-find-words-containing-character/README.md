# 2942. Find Words Containing Character

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-words-containing-character/)

## Problem

Return the indices of all words that contain the letter `x`, in any order.

**Example**
```
["leet","code"], "e"            → [0,1]
["abc","bcd","aaaa","cbc"], "a" → [0,2]
["abc","bcd","aaaa","cbc"], "z" → []
```

**Constraints**
* up to `50` words with up to `50` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-a-set-of-letters-per-word](v1-a-set-of-letters-per-word/README.md) | A set of letters per word | `O(L)` | `O(1)` | [▶ animation](v1-a-set-of-letters-per-word/animation/index.html) |
| [v2-search-each-word](v2-search-each-word/README.md) | Search each word | `O(L)` | `O(1)` | [▶ animation](v2-search-each-word/animation/index.html) |
