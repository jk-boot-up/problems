# 1967. Number of Strings That Appear as Substrings in Word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/)

## Problem

Return how many of the strings in `patterns` occur as a substring of `word`; equal patterns count separately.

**Example**
```
["a","abc","bc","d"], "abc"   → 3
["a","b","c"], "aaaaabbbbb"   → 2
["a","a","a"], "ab"           → 3
```

**Constraints**
* up to `100` patterns, all strings up to `100` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-each-pattern](v1-search-each-pattern/README.md) | Search each pattern | `O(p · |word| · m)` | `O(1)` | [▶ animation](v1-search-each-pattern/animation/index.html) |
| [v2-aho-corasick-automaton](v2-aho-corasick-automaton/README.md) | Aho-Corasick automaton | `O(L + |word|)` | `O(L)` | [▶ animation](v2-aho-corasick-automaton/animation/index.html) |
