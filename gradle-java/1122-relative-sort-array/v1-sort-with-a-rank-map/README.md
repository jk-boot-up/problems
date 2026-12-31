# 1122. Relative Sort Array — v1: Sort with a rank map

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/relative-sort-array/)

## Problem

Sort `arr1` so that its elements follow the order of `arr2` (different values, all contained in `arr1`); the others come at the end in ascending order.

**Example**
```
[2,3,1,3,2,4,6,7,9,2,19], [2,1,4,3,9,6] → [2,2,2,1,4,3,3,9,6,7,19]
[28,6,22,8,44,17], [22,28,8,6]          → [22,28,8,6,17,44]
```

**Constraints**
* up to `1000` elements, values from 0 to 1000

## Approach: Sort with a rank map

> Compare by the position in arr2 first, then by value.

**Comparator.** The map stores the position of every value of `arr2`; all others get the same rank behind them, so that the value decides. Works for any range of values.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — map and boxed copy.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1122/v1/RelativeSortArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1122/v1/RelativeSortArrayTest.java` | JUnit 6 tests |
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

* [v2-counting-sort](../v2-counting-sort/README.md): Counting sort (`O(n + V)` time, `O(V)` space)
