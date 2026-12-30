# 14. Longest Common Prefix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-common-prefix/)

## Problem

Return the longest common prefix shared by all strings in `strs`, or `""` if there is none.

**Example 1**
```
Input:  strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2**
```
Input:  strs = ["dog","racecar","car"]
Output: ""
```

**Constraints**
* `1 <= strs.length <= 200`
* `0 <= strs[i].length <= 200`, lowercase English letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-the-two-extremes](v1-compare-the-two-extremes/README.md) | Compare the two extremes | `O(L · n log n)` | `O(n)` | [▶ animation](v1-compare-the-two-extremes/animation/index.html) |
| [v2-vertical-scan](v2-vertical-scan/README.md) | Vertical scan | `O(S)` | `O(1)` | [▶ animation](v2-vertical-scan/animation/index.html) |
