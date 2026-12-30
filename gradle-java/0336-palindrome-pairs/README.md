# 336. Palindrome Pairs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-pairs/)

## Problem

Return all pairs `[i, j]`, `i != j`, for which `words[i] + words[j]` is a palindrome. All words are different.

**Example**
```
["abcd","dcba","lls","s","sssll"] → [[0,1],[1,0],[3,2],[2,4]]
["bat","tab","cat"]               → [[0,1],[1,0]]
["a",""]                          → [[0,1],[1,0]]
```

**Constraints**
* up to `5000` words with up to `300` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(w² · l)` | `O(1)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-split-each-word-and-look-up-the-reverse](v2-split-each-word-and-look-up-the-reverse/README.md) | Split each word and look up the reverse | `O(w · l²)` | `O(w · l)` | [▶ animation](v2-split-each-word-and-look-up-the-reverse/animation/index.html) |
