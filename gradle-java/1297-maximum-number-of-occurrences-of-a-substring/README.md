# 1297. Maximum Number of Occurrences of a Substring

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-occurrences-of-a-substring/)

## Problem

Return how often the most frequent substring occurs that has at most `maxLetters` different letters and a length between `minSize` and `maxSize`. Occurrences may overlap.

**Example**
```
"aababcaab", maxLetters = 2, minSize = 3, maxSize = 4 → 2
"aaaa", maxLetters = 1, minSize = 3, maxSize = 3      → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= minSize <= maxSize <= 26`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-allowed-length](v1-count-every-allowed-length/README.md) | Count every allowed length | `O(n · maxSize²)` | `O(n · maxSize²)` | [▶ animation](v1-count-every-allowed-length/animation/index.html) |
| [v2-only-the-smallest-size-matters](v2-only-the-smallest-size-matters/README.md) | Only the smallest size matters | `O(n · minSize)` | `O(n · minSize)` | [▶ animation](v2-only-the-smallest-size-matters/animation/index.html) |
