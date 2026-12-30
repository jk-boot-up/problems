# 923. 3Sum With Multiplicity

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/3sum-with-multiplicity/)

## Problem

Return the number of index triples `i < j < k` with `arr[i] + arr[j] + arr[k] == target`, modulo `10^9 + 7`.

**Example**
```
[1,1,2,2,3,3,4,4,5,5], target = 8 → 20
[1,1,2,2,2,2], target = 5         → 12
```

**Constraints**
* `3 <= arr.length <= 3000`, `0 <= arr[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-pair-sums-on-the-way](v1-count-pair-sums-on-the-way/README.md) | Count pair sums on the way | `O(n²)` | `O(1)` | [▶ animation](v1-count-pair-sums-on-the-way/animation/index.html) |
| [v2-combine-values-not-indices](v2-combine-values-not-indices/README.md) | Combine values, not indices | `O(n + V²)` | `O(1)` | [▶ animation](v2-combine-values-not-indices/animation/index.html) |
