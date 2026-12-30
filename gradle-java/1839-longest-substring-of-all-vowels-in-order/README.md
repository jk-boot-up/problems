# 1839. Longest Substring Of All Vowels in Order

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-substring-of-all-vowels-in-order/)

## Problem

A string is beautiful if it contains all vowels `a e i o u` and they are in alphabetical order. Return the length of the longest beautiful substring of `word` (only vowels), or 0.

**Example**
```
"aeiaaioaaaaeiiiiouuuooaauuaeiu" → 13
"aeeeiiiioooauuuaeiou"           → 5
"a"                              → 0
```

**Constraints**
* `1 <= word.length <= 5 * 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-expect-the-vowels-one-after-another](v1-expect-the-vowels-one-after-another/README.md) | Expect the vowels one after another | `O(n)` | `O(1)` | [▶ animation](v1-expect-the-vowels-one-after-another/animation/index.html) |
| [v2-count-length-and-kinds](v2-count-length-and-kinds/README.md) | Count length and kinds | `O(n)` | `O(1)` | [▶ animation](v2-count-length-and-kinds/animation/index.html) |
