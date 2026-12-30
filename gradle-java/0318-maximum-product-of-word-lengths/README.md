# 318. Maximum Product of Word Lengths

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-word-lengths/)

## Problem

Return the maximum value of `length(a) * length(b)` over two words of `words` that share **no** letters. Return 0 if no such pair exists.

**Example**
```
["abcw","baz","foo","bar","xtfn","abcdef"] → 16   ("abcw", "xtfn")
["a","ab","abc","d","cd","bcd","abcd"]     → 4    ("ab", "cd")
["a","aa","aaa","aaaa"]                    → 0
```

**Constraints**
* `2 <= words.length <= 1000`, lower-case words of length at most 1000

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-the-letters-directly](v1-compare-the-letters-directly/README.md) | Compare the letters directly | `O(L²)` | `O(1)` | [▶ animation](v1-compare-the-letters-directly/animation/index.html) |
| [v2-letter-bitmasks](v2-letter-bitmasks/README.md) | Letter bitmasks | `O(L + n²)` | `O(n)` | [▶ animation](v2-letter-bitmasks/animation/index.html) |
