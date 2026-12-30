# 1888. Minimum Number of Flips to Make the Binary String Alternating

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/)

## Problem

Two operations are allowed on the binary string `s`: move the first character to the end (free), or flip any character (cost 1). Return the lowest cost to make `s` alternating.

**Example**
```
"111000" → 2
"010"    → 0
"1110"   → 1
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-for-each-rotation](v1-count-for-each-rotation/README.md) | Count for each rotation | `O(n²)` | `O(1)` | [▶ animation](v1-count-for-each-rotation/animation/index.html) |
| [v2-rotate-the-counter-not-the-string](v2-rotate-the-counter-not-the-string/README.md) | Rotate the counter, not the string | `O(n)` | `O(1)` | [▶ animation](v2-rotate-the-counter-not-the-string/animation/index.html) |
