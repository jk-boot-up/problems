# 953. Verifying an Alien Dictionary

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/verifying-an-alien-dictionary/)

## Problem

Return whether `words` are sorted according to the alphabet `order`. A word that is the beginning of another one comes first.

**Example**
```
["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz"   → true
["word","world","row"], "worldabcefghijkmnpqstuvxyz" → false
["apple","app"], normal alphabet                     → false
```

**Constraints**
* up to `100` words with up to `20` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-translate-and-compare](v1-translate-and-compare/README.md) | Translate and compare | `O(n)` | `O(n)` | [▶ animation](v1-translate-and-compare/animation/index.html) |
| [v2-compare-neighbours-by-rank](v2-compare-neighbours-by-rank/README.md) | Compare neighbours by rank | `O(n)` | `O(1)` | [▶ animation](v2-compare-neighbours-by-rank/animation/index.html) |
