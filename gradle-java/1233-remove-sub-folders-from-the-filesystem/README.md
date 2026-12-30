# 1233. Remove Sub-Folders from the Filesystem

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem/)

## Problem

Remove every folder that lies inside another folder of the list. Return the remaining ones in any order.

**Example**
```
["/a","/a/b","/c/d","/c/d/e","/c/f"] → ["/a","/c/d","/c/f"]
["/a","/a/b/c","/a/b/d"]             → ["/a"]
["/a/b/c","/a/b/ca","/a/b/d"]        → all three
```

**Constraints**
* up to `4 * 10^4` folders of length up to 100

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-up-all-parents](v1-look-up-all-parents/README.md) | Look up all parents | `O(n · L²)` | `O(n · L)` | [▶ animation](v1-look-up-all-parents/animation/index.html) |
| [v2-sort-and-compare-with-the-last-kept](v2-sort-and-compare-with-the-last-kept/README.md) | Sort and compare with the last kept | `O(n log n · L)` | `O(n)` | [▶ animation](v2-sort-and-compare-with-the-last-kept/animation/index.html) |
| [v3-trie-of-folder-names](v3-trie-of-folder-names/README.md) | Trie of folder names | `O(C)` | `O(C)` | [▶ animation](v3-trie-of-folder-names/animation/index.html) |
