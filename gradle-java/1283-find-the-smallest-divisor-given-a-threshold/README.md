# 1283. Find the Smallest Divisor Given a Threshold

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/)

## Problem

Choose a positive integer divisor, divide every element of `nums` by it rounding **up**, and add the results. Return the smallest divisor
for which this sum is at most `threshold`.

**Example**
```
nums = [1,2,5,9], threshold = 6 → 5   (1 + 1 + 1 + 2 = 5)
nums = [44,22,33,11,1], threshold = 5 → 44
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4 <= threshold <= 10^6`, `1 <= nums[i] <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-one-divisor-after-another](v1-try-one-divisor-after-another/README.md) | Try one divisor after another | `O(n · M)` | `O(1)` | [▶ animation](v1-try-one-divisor-after-another/animation/index.html) |
| [v2-binary-search-on-the-divisor](v2-binary-search-on-the-divisor/README.md) | Binary search on the divisor | `O(n log M)` | `O(1)` | [▶ animation](v2-binary-search-on-the-divisor/animation/index.html) |
