# 2785. Sort Vowels in a String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-vowels-in-a-string/)

## Problem

Consonants keep their places. The vowels (`a e i o u`, in lower and upper case) are rearranged by ascending ASCII value; capitals come first. Return the new string.

**Example**
```
"lEetcOde" → "lEOtcede"
"lYmpH"    → "lYmpH"
```

**Constraints**
* `1 <= s.length <= 10^5`, only letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-vowels](v1-sort-the-vowels/README.md) | Sort the vowels | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-vowels/animation/index.html) |
| [v2-counting-sort](v2-counting-sort/README.md) | Counting sort | `O(n)` | `O(n)` | [▶ animation](v2-counting-sort/animation/index.html) |
