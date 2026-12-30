# 819. Most Common Word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-common-word/)

## Problem

Return the most frequent word of `paragraph` that is not in `banned`, in lower case. Upper and lower case do not matter, and punctuation separates words. The answer is unique.

**Example**
```
"Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"] → "ball"
"a.", banned = []                                                           → "a"
```

**Constraints**
* `1 <= paragraph.length <= 1000`; symbols are `!?',;.` and space

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-words](v1-compare-all-words/README.md) | Compare all words | `O(w² · l)` | `O(n)` | [▶ animation](v1-compare-all-words/animation/index.html) |
| [v2-count-while-reading](v2-count-while-reading/README.md) | Count while reading | `O(n + b)` | `O(n + b)` | [▶ animation](v2-count-while-reading/animation/index.html) |
