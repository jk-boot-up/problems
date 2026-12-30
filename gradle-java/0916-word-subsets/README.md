# 916. Word Subsets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-subsets/)

## Problem

`b` is a subset of `a` if every letter occurs in `a` at least as often as in `b`. Return all words of `words1` for which every word of `words2` is a subset.

**Example**
```
["amazon","apple","facebook","google","leetcode"], ["e","o"]   → ["facebook","google","leetcode"]
["amazon","apple","facebook","google","leetcode"], ["lc","eo"] → ["leetcode"]
```

**Constraints**
* up to `10^4` words with up to `10` letters each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-pair](v1-test-every-pair/README.md) | Test every pair | `O(n · m · 26)` | `O(1)` | [▶ animation](v1-test-every-pair/animation/index.html) |
| [v2-combine-all-requirements](v2-combine-all-requirements/README.md) | Combine all requirements | `O(L)` | `O(1)` | [▶ animation](v2-combine-all-requirements/animation/index.html) |
