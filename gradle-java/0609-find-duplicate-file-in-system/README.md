# 609. Find Duplicate File in System

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-duplicate-file-in-system/)

## Problem

Each entry of `paths` has the form `"dir name1(content1) name2(content2) …"`. Return all groups of at least two files with the same content, as full paths, in any order.

**Example**
```
["root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)"]
→ [["root/a/2.txt","root/c/d/4.txt"], ["root/a/1.txt","root/c/3.txt"]]
```

**Constraints**
* up to `5 * 10^5` characters in total

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-files](v1-compare-all-files/README.md) | Compare all files | `O(f² · c)` | `O(n)` | [▶ animation](v1-compare-all-files/animation/index.html) |
| [v2-group-paths-by-content](v2-group-paths-by-content/README.md) | Group paths by content | `O(n)` | `O(n)` | [▶ animation](v2-group-paths-by-content/animation/index.html) |
