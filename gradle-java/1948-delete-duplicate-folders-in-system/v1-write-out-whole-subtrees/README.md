# 1948. Delete Duplicate Folders in System — v1: Write out whole subtrees

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-duplicate-folders-in-system/)

## Problem

Each path is a list of folder names from the root. Two folders are identical if they contain the same non-empty set of identical subfolders (their own names do not matter). All identical folders are marked together with their subfolders and then deleted once. Return the remaining paths in any order.

**Example**
```
[[a],[c],[d],[a,b],[c,b],[d,a]] → [[d],[d,a]]
[[a,b],[c,d],[c],[a]]           → all four paths
```

**Constraints**
* up to `2 * 10^4` paths, each parent folder is also given

## Approach: Write out whole subtrees

> The key of a folder is the complete text of everything inside.

**Serialization.** The text of a folder contains the texts of all subfolders in parentheses. In a deep chain, each level repeats everything below, so the texts can become long.

* Time: **O(L²)** — for deep trees, every level copies the text below it.
* Space: **O(L²)** — all the texts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1948/v1/DuplicateFolders.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1948/v1/DuplicateFoldersTest.java` | JUnit 6 tests |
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

* [v2-number-the-shapes](../v2-number-the-shapes/README.md): Number the shapes (`O(L log L)` time, `O(L)` space)
