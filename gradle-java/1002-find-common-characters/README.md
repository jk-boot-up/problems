# 1002. Find Common Characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-common-characters/)

## Problem

Return all letters that occur in every word, including repetitions, in any order.

**Example**
```
["bella","label","roller"] → ["e","l","l"]
["cool","lock","cook"]     → ["c","o"]
```

**Constraints**
* up to `100` words with up to `100` lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cross-out-letters](v1-cross-out-letters/README.md) | Cross out letters | `O(m · L)` | `O(L)` | [▶ animation](v1-cross-out-letters/animation/index.html) |
| [v2-minimum-of-the-letter-counts](v2-minimum-of-the-letter-counts/README.md) | Minimum of the letter counts | `O(L)` | `O(1)` | [▶ animation](v2-minimum-of-the-letter-counts/animation/index.html) |
