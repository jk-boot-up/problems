# 1481. Least Number of Unique Integers after K Removals — v2: Remove rare values first, with buckets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/)

## Problem

Remove exactly `k` elements from `arr`. Return the smallest possible number of different values that remain.

**Example**
```
[5,5,4], k = 1         → 1
[4,3,1,1,3,3,2], k = 3 → 2
```

**Constraints**
* `1 <= arr.length <= 10^5`, `0 <= k <= arr.length`

## Approach: Remove rare values first, with buckets

> A value disappears only when all its copies are removed, so start with the smallest counts.

**Counting sort of the counts.** Count each value, then count how many values have each frequency. Go through the frequencies from 1 upwards: with `k` removals left, `min(k / f, values with f)` values can be removed completely.

* Time: **O(n)** — frequencies are at most `n`, so no sorting is needed.
* Space: **O(n)** — map and buckets.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1481/v2/LeastUniqueIntegers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1481/v2/LeastUniqueIntegersTest.java` | JUnit 6 tests |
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

* [v1-sort-the-counts](../v1-sort-the-counts/README.md): Sort the counts (`O(n log n)` time, `O(n)` space)
