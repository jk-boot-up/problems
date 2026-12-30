# 1768. Merge Strings Alternately

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/merge-strings-alternately/)

## Problem

Merge `word1` and `word2` by alternating their letters, starting with `word1`. If one is longer, append its remaining letters.

**Example**
```
"abc", "pqr"  → "apbqcr"
"ab", "pqrs"  → "apbqrs"
```

**Constraints**
* `1 <= word1.length, word2.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-alternating-pointers](v1-alternating-pointers/README.md) | Alternating pointers | `O(m + n)` | `O(m + n)` | [▶ animation](v1-alternating-pointers/animation/index.html) |
| [v2-one-index-for-both](v2-one-index-for-both/README.md) | One index for both | `O(m + n)` | `O(m + n)` | [▶ animation](v2-one-index-for-both/animation/index.html) |
