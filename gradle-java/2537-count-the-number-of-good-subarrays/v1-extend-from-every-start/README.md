# 2537. Count the Number of Good Subarrays — v1: Extend from every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-good-subarrays/)

## Problem

A subarray is good if it contains at least `k` pairs of equal elements at different indices. Return the number of good subarrays.

**Example**
```
[1,1,1,1,1], k = 10    → 1
[3,1,4,3,2,2,4], k = 2 → 4
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Extend from every start

> For each start, find the first end with enough pairs; all later ends count too.

**Brute force with a shortcut.** Extending never loses pairs, so after the first good end `j` there are `n - j` good subarrays for this start.

* Time: **O(n²)** — a scan per start.
* Space: **O(n)** — the counts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2537/v1/GoodSubarraysWithPairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2537/v1/GoodSubarraysWithPairsTest.java` | JUnit 6 tests |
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

* [v2-smallest-window-with-k-pairs](../v2-smallest-window-with-k-pairs/README.md): Smallest window with k pairs (`O(n)` time, `O(n)` space)
