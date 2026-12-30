# 680. Valid Palindrome II

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-palindrome-ii/)

## Problem

Return `true` if `s` can be a palindrome after deleting **at most one** character.

**Example**
```
"aba" → true,   "abca" → true (delete 'c'),   "abc" → false
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-delete-each-letter-once](v1-delete-each-letter-once/README.md) | Delete each letter once | `O(n²)` | `O(n)` | [▶ animation](v1-delete-each-letter-once/animation/index.html) |
| [v2-two-pointers-with-one-skip](v2-two-pointers-with-one-skip/README.md) | Two pointers with one skip | `O(n)` | `O(1)` | [▶ animation](v2-two-pointers-with-one-skip/animation/index.html) |
