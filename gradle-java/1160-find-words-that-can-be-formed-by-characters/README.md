# 1160. Find Words That Can Be Formed by Characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/)

## Problem

A word is good if it can be written with the letters of `chars`, using each at most once per word. Return the sum of the lengths of all good words.

**Example**
```
["cat","bt","hat","tree"], "atach"                → 6
["hello","world","leetcode"], "welldonehoneyr"    → 10
```

**Constraints**
* up to `1000` words with up to `100` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cross-out-letters](v1-cross-out-letters/README.md) | Cross out letters | `O(n · m)` | `O(m)` | [▶ animation](v1-cross-out-letters/animation/index.html) |
| [v2-compare-letter-counts](v2-compare-letter-counts/README.md) | Compare letter counts | `O(n)` | `O(1)` | [▶ animation](v2-compare-letter-counts/animation/index.html) |
