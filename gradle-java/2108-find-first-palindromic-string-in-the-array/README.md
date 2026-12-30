# 2108. Find First Palindromic String in the Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/)

## Problem

Return the first string in `words` that is a palindrome, or `""` if there is none.

**Example**
```
["abc","car","ada","racecar","cool"] → "ada"
["notapalindrome","racecar"]         → "racecar"
["def","ghi"]                        → ""
```

**Constraints**
* `1 <= words.length <= 100`, `1 <= words[i].length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-the-reversed-word](v1-compare-with-the-reversed-word/README.md) | Compare with the reversed word | `O(L)` | `O(w)` | [▶ animation](v1-compare-with-the-reversed-word/animation/index.html) |
| [v2-two-pointer-check-per-word](v2-two-pointer-check-per-word/README.md) | Two-pointer check per word | `O(total length)` | `O(1)` | [▶ animation](v2-two-pointer-check-per-word/animation/index.html) |
