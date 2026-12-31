# 1537. Get the Maximum Score — v1: Recursion from each position

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/get-the-maximum-score/)

## Problem

`nums1` and `nums2` are strictly increasing. A path runs through one of them from left to right and may switch to the other array at a value that occurs in both. Return the largest sum of the visited values (common values count once), modulo `10^9 + 7`.

**Example**
```
[2,4,5,8,10], [4,6,8,9]      → 30   (2, 4, 6, 8, 10)
[1,3,5,7,9], [3,5,100]       → 109
[1,2,3,4,5], [6,7,8,9,10]    → 40
```

**Constraints**
* up to `10^5` values each

## Approach: Recursion from each position

> The best score from a position is its value plus the best continuation; at a common value, compare both arrays.

**DP from the right.** `best1[i]` is the largest sum starting at `nums1[i]`. If the value also occurs in `nums2`, the path may go on in either array. A map finds the partner position. Processing the values from the largest to the smallest makes all later results available.

* Time: **O(m + n)** — each position once, with a hash lookup.
* Space: **O(m + n)** — two tables and the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1537/v1/MaximumPathScore.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1537/v1/MaximumPathScoreTest.java` | JUnit 6 tests |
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

* [v2-best-of-the-parts-between-common-values](../v2-best-of-the-parts-between-common-values/README.md): Best of the parts between common values (`O(m + n)` time, `O(1)` space)
