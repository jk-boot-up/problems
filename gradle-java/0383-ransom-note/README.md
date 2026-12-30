# 383. Ransom Note

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ransom-note/)

## Problem

Return `true` if `ransomNote` can be built from the letters of `magazine`, using each magazine letter at most once.

**Example 1**
```
Input:  ransomNote = "a", magazine = "b"
Output: false
```

**Example 2**
```
Input:  ransomNote = "aa", magazine = "aab"
Output: true
```

**Constraints**
* `1 <= ransomNote.length, magazine.length <= 10^5`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-strike-out-letters](v1-strike-out-letters/README.md) | Strike out letters | `O(m · n)` | `O(m)` | [▶ animation](v1-strike-out-letters/animation/index.html) |
| [v2-letter-counts](v2-letter-counts/README.md) | Letter counts | `O(m + n)` | `O(1)` | [▶ animation](v2-letter-counts/animation/index.html) |
