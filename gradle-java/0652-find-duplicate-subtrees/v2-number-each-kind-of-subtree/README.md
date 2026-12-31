# 652. Find Duplicate Subtrees — v2: Number each kind of subtree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-duplicate-subtrees/)

## Problem

Return one root for each kind of subtree that occurs at least twice (same structure and values).

**Example**
```
[1,2,3,4,null,2,4,null,null,4] → [[2,4],[4]]
[2,1,1]                        → [[1]]
[2,2,2,3,null,3,null]          → [[2,3],[3]]
```

**Constraints**
* up to `5000` nodes, `-200 <= val <= 200`

## Approach: Number each kind of subtree

> A subtree is described by its value and the numbers of its children, so keys stay short.

**Identifiers.** Process the children first. The triple of left number, value and right number describes the subtree completely; a new triple gets the next free number, 0 means no child. Count each number and report the subtree when the count becomes 2.

* Time: **O(n)** — one short key per node.
* Space: **O(n)** — map, counts and recursion.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0652/v2/DuplicateSubtrees.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0652/v2/DuplicateSubtreesTest.java` | JUnit 6 tests |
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

* [v1-serialize-every-subtree](../v1-serialize-every-subtree/README.md): Serialize every subtree (`O(n²)` time, `O(n²)` space)
