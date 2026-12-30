# 1268. Search Suggestions System

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-suggestions-system/)

## Problem

As each character of `searchWord` is typed, suggest up to three products that start with the typed prefix, in lexicographic order.
Return the list of suggestions after each character.

**Example**
```
products = ["mobile","mouse","moneypot","monitor","mousepad"], searchWord = "mouse"
→ [["mobile","moneypot","monitor"],["mobile","moneypot","monitor"],["mouse","mousepad"],["mouse","mousepad"],["mouse","mousepad"]]
```

**Constraints**
* `1 <= products.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-products](v1-test-all-products/README.md) | Test all products | `O(n log n + L · n)` | `O(n)` | [▶ animation](v1-test-all-products/animation/index.html) |
| [v2-sort-binary-search-per-prefix](v2-sort-binary-search-per-prefix/README.md) | Sort + binary search per prefix | `O(n log n + L·(log n + 3))` | `O(n)` | [▶ animation](v2-sort-binary-search-per-prefix/animation/index.html) |
