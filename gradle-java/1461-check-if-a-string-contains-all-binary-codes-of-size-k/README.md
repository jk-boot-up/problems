# 1461. Check If a String Contains All Binary Codes of Size K

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/)

## Problem

Return whether every binary code of length `k` is a substring of the binary string `s`.

**Example**
```
"00110110", k = 2 → true
"0110", k = 1     → true
"0110", k = 2     → false   (00 is missing)
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`, `1 <= k <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-set-of-substrings](v1-set-of-substrings/README.md) | Set of substrings | `O(n · k)` | `O(2^k · k)` | [▶ animation](v1-set-of-substrings/animation/index.html) |
| [v2-rolling-number](v2-rolling-number/README.md) | Rolling number | `O(n + 2^k)` | `O(2^k)` | [▶ animation](v2-rolling-number/animation/index.html) |
