# 609. Find Duplicate File in System — v2: Group paths by content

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

## Approach: Group paths by content

> Use the content of a file as the key and collect all paths with this key.

**Content as key.** Split each line at the spaces; the first part is the directory. For every file, cut out the name and the content between the brackets. Append the path to the list of this content. Lists with two or more paths are the answer.

* Time: **O(n)** — `n` is the total number of characters.
* Space: **O(n)** — contents and paths.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0609/v2/DuplicateFiles.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0609/v2/DuplicateFilesTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-compare-all-files](../v1-compare-all-files/README.md): Compare all files (`O(f² · c)` time, `O(n)` space)
