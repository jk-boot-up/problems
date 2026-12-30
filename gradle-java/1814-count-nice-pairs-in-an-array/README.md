# 1814. Count Nice Pairs in an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-nice-pairs-in-an-array/)

## Problem

`rev(x)` reverses the digits of `x` (rev(120) = 21). Count the pairs `i < j` with `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`, modulo `10^9 + 7`.

**Example**
```
[42,11,1,97]     → 2
[13,10,35,24,76] → 4
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(n²)` | `O(n)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-separate-both-sides](v2-separate-both-sides/README.md) | Separate both sides | `O(n · d)` | `O(n)` | [▶ animation](v2-separate-both-sides/animation/index.html) |
