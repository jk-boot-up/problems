# 692. Top K Frequent Words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/top-k-frequent-words/)

## Problem

Return the `k` most frequent words, sorted by frequency (highest first); equal frequencies are sorted alphabetically.

**Example**
```
["i","love","leetcode","i","love","coding"], k = 2 → ["i","love"]
["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4 → ["the","is","sunny","day"]
```

**Constraints**
* `1 <= words.length <= 500`; `k` is valid.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-all-words](v1-sort-all-words/README.md) | Sort all words | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-all-words/animation/index.html) |
| [v2-counting-bounded-heap](v2-counting-bounded-heap/README.md) | Counting + bounded heap | `O(n log k)` | `O(n)` | [▶ animation](v2-counting-bounded-heap/animation/index.html) |
