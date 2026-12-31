# 381. Insert Delete GetRandom O(1) - Duplicates allowed — v2: List plus sets of positions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/)

## Problem

Design a collection that may hold duplicates, with average O(1) `insert(val)` (true if `val` was not present), `remove(val)` (removes one copy; true if it was present) and `getRandom()` (each element equally likely, so more copies mean a higher chance).

**Example**
```
insert(1) → true, insert(1) → false, insert(2) → true
getRandom() → 1 with probability 2/3, remove(1) → true, getRandom() → 1 or 2
```

**Constraints**
* up to `2 * 10^5` calls

## Approach: List plus sets of positions

> Fill the hole of a removed value with the last element, and keep a set of positions for each value.

**Swap with the last.** A list allows random access. For every value, a set stores all its positions. To remove, take any position of the value, move the last element there, and update that element's position set; then drop the list's end.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — list and positions.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0381/v2/RandomizedCollection.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0381/v2/RandomizedCollectionTest.java` | JUnit 6 tests |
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

* [v1-plain-list](../v1-plain-list/README.md): Plain list (`O(n)` time, `O(n)` space)
