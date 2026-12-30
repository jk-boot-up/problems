# 520. Detect Capital

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-capital/)

## Problem

The use of capitals is right if all letters are capitals (`USA`), none is (`leetcode`), or only the first one (`Google`). Return whether `word` is written correctly.

**Example**
```
"USA"  → true
"FlaG" → false
```

**Constraints**
* `1 <= word.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-the-second-letter](v1-compare-with-the-second-letter/README.md) | Compare with the second letter | `O(n)` | `O(1)` | [▶ animation](v1-compare-with-the-second-letter/animation/index.html) |
| [v2-count-the-capitals](v2-count-the-capitals/README.md) | Count the capitals | `O(n)` | `O(1)` | [▶ animation](v2-count-the-capitals/animation/index.html) |
