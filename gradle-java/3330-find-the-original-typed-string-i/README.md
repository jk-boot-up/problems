# 3330. Find the Original Typed String I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-original-typed-string-i/)

## Problem

While typing, at most one key was pressed too long, so that its character appears more often than intended. Return how many different texts may have been intended when `word` appeared.

**Example**
```
"abbcccc" → 5
"abcd"    → 1
"aaaa"    → 4
```

**Constraints**
* `1 <= word.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-generate-all-texts](v1-generate-all-texts/README.md) | Generate all texts | `O(n²)` | `O(n²)` | [▶ animation](v1-generate-all-texts/animation/index.html) |
| [v2-count-equal-neighbours](v2-count-equal-neighbours/README.md) | Count equal neighbours | `O(n)` | `O(1)` | [▶ animation](v2-count-equal-neighbours/animation/index.html) |
