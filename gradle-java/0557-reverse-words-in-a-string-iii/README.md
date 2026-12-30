# 557. Reverse Words in a String III

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-words-in-a-string-iii/)

## Problem

Reverse the characters of every word in `s` while keeping the word order and the single spaces.

**Example**
```
"Let's take LeetCode contest" → "s'teL ekat edoCteeL tsetnoc"
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`; words are separated by single spaces.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-split-and-join](v1-split-and-join/README.md) | Split and join | `O(n)` | `O(n)` | [▶ animation](v1-split-and-join/animation/index.html) |
| [v2-reverse-each-word](v2-reverse-each-word/README.md) | Reverse each word | `O(n)` | `O(n)` | [▶ animation](v2-reverse-each-word/animation/index.html) |
