# 3076. Shortest Uncommon Substring in an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/)

## Problem

For each string of `arr`, return its shortest substring that occurs in no other string of the array. For equal lengths, take the lexicographically smallest one; if there is none, return `""`.

**Example**
```
["cab","ad","bad","c"] → ["ab","","ba",""]
["abc","bcd","abcd"]   → ["","","abcd"]
```

**Constraints**
* up to `100` strings with up to `20` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-in-all-other-words](v1-search-in-all-other-words/README.md) | Search in all other words | `O(n² · L⁴)` | `O(L)` | [▶ animation](v1-search-in-all-other-words/animation/index.html) |
| [v2-count-the-words-per-substring](v2-count-the-words-per-substring/README.md) | Count the words per substring | `O(n · L³)` | `O(n · L³)` | [▶ animation](v2-count-the-words-per-substring/animation/index.html) |
