# 792. Number of Matching Subsequences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-matching-subsequences/)

## Problem

Return how many of the `words` are subsequences of `s`.

**Example**
```
"abcde", ["a","bb","acd","ace"]                          → 3
"dsahjpjauf", ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"] → 2
```

**Constraints**
* `s.length <= 5 * 10^4`, up to `5000` words with up to `50` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-s-for-each-word](v1-scan-s-for-each-word/README.md) | Scan s for each word | `O(w · |s|)` | `O(1)` | [▶ animation](v1-scan-s-for-each-word/animation/index.html) |
| [v2-binary-search-in-letter-positions](v2-binary-search-in-letter-positions/README.md) | Binary search in letter positions | `O(|s| + L log |s|)` | `O(|s|)` | [▶ animation](v2-binary-search-in-letter-positions/animation/index.html) |
| [v3-words-waiting-for-a-letter](v3-words-waiting-for-a-letter/README.md) | Words waiting for a letter | `O(|s| + L)` | `O(w)` | [▶ animation](v3-words-waiting-for-a-letter/animation/index.html) |
