# 1110. Delete Nodes And Return Forest — v2: Level by level

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-nodes-and-return-forest/)

## Problem

Delete every node whose value is in `to_delete`. The remaining nodes form a forest; return the roots of its trees, in any order.

**Example**
```
root = [1,2,3,4,5,6,7], to_delete = [3,5] → [[1,2,null,4],[6],[7]]
root = [1,2,4,null,3],  to_delete = [3]   → [[1,2,4]]
```

**Constraints**
* `1 <= n <= 1000`, distinct values

## Approach: Level by level

> Cut the links to deleted children and collect the new roots.

**Breadth-first search.** Each node decides about its children. A child to be deleted loses its link. A child that stays becomes a root if its parent is deleted. Every child enters the queue, also a deleted one, because its own children must be checked.

* Time: **O(n + d)** — `n` nodes and `d` values to delete.
* Space: **O(n + d)** — queue and set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1110/v2/DeleteNodesForest.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1110/v2/DeleteNodesForestTest.java` | JUnit 6 tests |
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

* [v1-post-order-with-a-delete-set](../v1-post-order-with-a-delete-set/README.md): Post-order with a delete set (`O(n + d)` time, `O(h + d)` space)
