# 3035. Maximum Palindromes After Operations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-palindromes-after-operations/)

## Problem

You may swap any two characters, also between different `words`, any number of times. Return the largest number of words that can be palindromes at the same time.

**Example**
```
["abbb","ba","aa"] → 3
["abc","ab"]       → 2
["cd","ef","a"]    → 1
```

**Constraints**
* `1 <= words.length <= 1000`, `1 <= words[i].length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-choose-words-with-a-knapsack](v1-choose-words-with-a-knapsack/README.md) | Choose words with a knapsack | `O(n · C)` | `O(C)` | [▶ animation](v1-choose-words-with-a-knapsack/animation/index.html) |
| [v2-spend-pairs-on-short-words](v2-spend-pairs-on-short-words/README.md) | Spend pairs on short words | `O(C + n log n)` | `O(n)` | [▶ animation](v2-spend-pairs-on-short-words/animation/index.html) |
