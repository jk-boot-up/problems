# 1903. Largest Odd Number in String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-odd-number-in-string/)

## Problem

Return the largest odd number that is a non-empty substring of `num`, or `""` if there is none.

**Example**
```
"52"    → "5"
"4206"  → ""
"35427" → "35427"
```

**Constraints**
* `1 <= num.length <= 10^5`, no leading zeros

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-substrings](v1-test-all-substrings/README.md) | Test all substrings | `O(n³)` | `O(n)` | [▶ animation](v1-test-all-substrings/animation/index.html) |
| [v2-last-odd-digit](v2-last-odd-digit/README.md) | Last odd digit | `O(n)` | `O(1)` | [▶ animation](v2-last-odd-digit/animation/index.html) |
