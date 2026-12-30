# 421. Maximum XOR of Two Numbers in an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/)

## Problem

Return the largest value of `nums[i] XOR nums[j]` with `0 <= i <= j < n`.

**Example**
```
[3,10,5,25,2,8]                         → 28   (5 XOR 25)
[14,70,53,83,49,91,36,80,92,51,66,70]   → 127
```

**Constraints**
* `1 <= n <= 2 * 10^5`, `0 <= nums[i] <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-bit-by-bit-with-a-set](v2-bit-by-bit-with-a-set/README.md) | Bit by bit with a set | `O(31 · n)` | `O(n)` | [▶ animation](v2-bit-by-bit-with-a-set/animation/index.html) |
| [v3-walk-against-the-bits](v3-walk-against-the-bits/README.md) | Walk against the bits | `O(31 · n)` | `O(31 · n)` | [▶ animation](v3-walk-against-the-bits/animation/index.html) |
