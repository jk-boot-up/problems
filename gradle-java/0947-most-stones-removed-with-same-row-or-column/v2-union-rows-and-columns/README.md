# 947. Most Stones Removed with Same Row or Column — v2: Union rows and columns

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/)

## Problem

A stone can be removed if another remaining stone is in the same row or column. Return the largest number of stones that can be removed.

**Example**
```
[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]] → 5
[[0,0],[0,2],[1,1],[2,0],[2,2]]       → 3
[[0,0]]                               → 0
```

**Constraints**
* `1 <= stones.length <= 1000`, coordinates up to `10^4`

## Approach: Union rows and columns

> All stones of a connected group but one can be removed, so count the groups.

**A stone joins its row with its column.** Treat every row and every column as a node, and each stone as a link between the two. In each connected group, stones can be removed from the outside in until one is left. The answer is stones minus groups.

* Time: **O(n · α(n))** — one union per stone.
* Space: **O(n)** — rows and columns that occur.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0947/v2/MostStonesRemoved.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0947/v2/MostStonesRemovedTest.java` | JUnit 6 tests |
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

* [v1-dfs-over-stones](../v1-dfs-over-stones/README.md): DFS over stones (`O(n²)` time, `O(n)` space)
