# 1758. Minimum Changes To Make Alternating Binary String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-changes-to-make-alternating-binary-string/)

## Problem

One operation changes a `0` to `1` or vice versa. Return the smallest number of operations so that no two neighbours are equal.

**Example**
```
"0100" → 1
"10"   → 0
"1111" → 2
```

**Constraints**
* `1 <= s.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-the-last-digit](v1-dp-over-the-last-digit/README.md) | DP over the last digit | `O(n)` | `O(1)` | [▶ animation](v1-dp-over-the-last-digit/animation/index.html) |
| [v2-count-differences-to-one-pattern](v2-count-differences-to-one-pattern/README.md) | Count differences to one pattern | `O(n)` | `O(1)` | [▶ animation](v2-count-differences-to-one-pattern/animation/index.html) |
