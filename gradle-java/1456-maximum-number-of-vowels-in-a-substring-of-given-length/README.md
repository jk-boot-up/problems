# 1456. Maximum Number of Vowels in a Substring of Given Length

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)

## Problem

Return the maximum number of vowels in any substring of `s` with length `k`.

**Example**
```
s = "abciiidef", k = 3 → 3,   s = "aeiou", k = 2 → 2,   s = "leetcode", k = 3 → 2
```

**Constraints**
* `1 <= k <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-each-part-again](v1-count-each-part-again/README.md) | Count each part again | `O(n · k)` | `O(1)` | [▶ animation](v1-count-each-part-again/animation/index.html) |
| [v2-fixed-sliding-window](v2-fixed-sliding-window/README.md) | Fixed sliding window | `O(n)` | `O(1)` | [▶ animation](v2-fixed-sliding-window/animation/index.html) |
