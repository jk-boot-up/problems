# 1233. Remove Sub-Folders from the Filesystem — v3: Trie of folder names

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

## Approach: Trie of folder names

> Build a tree of folder names and stop at the first marked folder on each path.

**Tree of names.** Insert all paths, one folder name per level, and mark where a listed folder ends. Then walk the tree from the root: when a marked node is reached, add it to the answer and do not go deeper.

* Time: **O(C)** — `C` characters in all paths, expected for the hash maps.
* Space: **O(C)** — the tree.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1233/v3/RemoveSubFolders.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1233/v3/RemoveSubFoldersTest.java` | JUnit 6 tests |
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

* [v1-look-up-all-parents](../v1-look-up-all-parents/README.md): Look up all parents (`O(n · L²)` time, `O(n · L)` space)
* [v2-sort-and-compare-with-the-last-kept](../v2-sort-and-compare-with-the-last-kept/README.md): Sort and compare with the last kept (`O(n log n · L)` time, `O(n)` space)
