# 389. Find the Difference

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-difference/)

## Problem

`t` is `s` shuffled with one extra letter added. Return that letter.

**Example**
```
s = "abcd", t = "abcde" → 'e',   s = "", t = "y" → 'y'
```

**Constraints**
* `0 <= s.length <= 1000`; `t.length == s.length + 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-both-texts](v1-sort-both-texts/README.md) | Sort both texts | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-both-texts/animation/index.html) |
| [v2-count-the-letters](v2-count-the-letters/README.md) | Count the letters | `O(n)` | `O(1)` | [▶ animation](v2-count-the-letters/animation/index.html) |
| [v3-xor-of-characters](v3-xor-of-characters/README.md) | XOR of characters | `O(n)` | `O(1)` | [▶ animation](v3-xor-of-characters/animation/index.html) |
