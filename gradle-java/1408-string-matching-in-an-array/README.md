# 1408. String Matching in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/string-matching-in-an-array/)

## Problem

Return all strings in `words` that are a substring of another word, in any order. All words are different.

**Example**
```
["mass","as","hero","superhero"] → ["as","hero"]
["leetcode","et","code"]         → ["et","code"]
["blue","green","bu"]            → []
```

**Constraints**
* up to `100` words with up to `30` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n² · L²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-trie-of-all-suffixes](v2-trie-of-all-suffixes/README.md) | Trie of all suffixes | `O(n · L²)` | `O(n · L²)` | [▶ animation](v2-trie-of-all-suffixes/animation/index.html) |
