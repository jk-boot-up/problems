# 2131. Longest Palindrome by Concatenating Two Letter Words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindrome-by-concatenating-two-letter-words/)

## Problem

All words have two letters. Choose some of them and join them in any order to get the longest possible palindrome; each can be used once. Return its length.

**Example**
```
["lc","cl","gg"]                → 6   ("lcggcl")
["ab","ty","yt","lc","cl","ab"] → 8
["cc","ll","xx"]                → 2
```

**Constraints**
* `1 <= words.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-a-partner](v1-search-a-partner/README.md) | Search a partner | `O(n²)` | `O(n)` | [▶ animation](v1-search-a-partner/animation/index.html) |
| [v2-table-of-waiting-words](v2-table-of-waiting-words/README.md) | Table of waiting words | `O(n)` | `O(1)` | [▶ animation](v2-table-of-waiting-words/animation/index.html) |
