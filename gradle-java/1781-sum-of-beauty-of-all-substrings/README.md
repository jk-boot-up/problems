# 1781. Sum of Beauty of All Substrings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-beauty-of-all-substrings/)

## Problem

The beauty of a string is the count of its most frequent letter minus the count of its least frequent letter that occurs. Return the sum of the beauty of all substrings of `s`.

**Example**
```
"aabcb"   → 5
"aabcbaa" → 17
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-substring-again](v1-count-every-substring-again/README.md) | Count every substring again | `O(n³)` | `O(1)` | [▶ animation](v1-count-every-substring-again/animation/index.html) |
| [v2-extend-each-substring](v2-extend-each-substring/README.md) | Extend each substring | `O(26 · n²)` | `O(1)` | [▶ animation](v2-extend-each-substring/animation/index.html) |
