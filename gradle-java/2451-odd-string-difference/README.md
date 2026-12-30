# 2451. Odd String Difference

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/odd-string-difference/)

## Problem

All words have equal length. The differences between neighbouring letters are the same for all words except one. Return this word.

**Example**
```
["adc","wzy","abc"]       → "abc"
["aaa","bob","ccc","ddd"] → "bob"
```

**Constraints**
* `3 <= words.length <= 100`, words of `2` to `20` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-group-by-differences](v1-group-by-differences/README.md) | Group by differences | `O(n · m)` | `O(m)` | [▶ animation](v1-group-by-differences/animation/index.html) |
| [v2-the-first-three-decide](v2-the-first-three-decide/README.md) | The first three decide | `O(n · m)` | `O(1)` | [▶ animation](v2-the-first-three-decide/animation/index.html) |
