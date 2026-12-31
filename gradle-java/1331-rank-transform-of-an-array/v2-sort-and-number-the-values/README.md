# 1331. Rank Transform of an Array — v2: Sort and number the values

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rank-transform-of-an-array/)

## Problem

Replace each element by its rank: the smallest value has rank 1, larger values have larger ranks, equal values the same, and ranks are as small as possible.

**Example**
```
[40,10,20,30] → [4,1,2,3]
[100,100,100] → [1,1,1]
```

**Constraints**
* `0 <= arr.length <= 10^5`

## Approach: Sort and number the values

> In a sorted copy, every new value gets the next rank; a map translates the original array.

**Map from value to rank.** Go through a sorted copy. A value that is not in the map yet gets the rank `map.size() + 1`. Then look up each element.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy and the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1331/v2/RankTransform.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1331/v2/RankTransformTest.java` | JUnit 6 tests |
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

* [v1-count-smaller-values](../v1-count-smaller-values/README.md): Count smaller values (`O(n²)` time, `O(n)` space)
