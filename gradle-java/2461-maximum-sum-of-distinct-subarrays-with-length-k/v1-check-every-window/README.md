# 2461. Maximum Sum of Distinct Subarrays With Length K — v1: Check every window

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/)

## Problem

Return the largest sum of a subarray of length `k` whose elements are all different, or 0.

**Example**
```
[1,5,4,2,9,9,9], k = 3 → 15
[4,4,4], k = 3         → 0
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Approach: Check every window

> Collect the elements of each window in a set.

**Brute force.** Stop at the first duplicate of a window.

* Time: **O(n · k)** — `k` elements per window.
* Space: **O(k)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2461/v1/DistinctWindowSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2461/v1/DistinctWindowSumTest.java` | JUnit 6 tests |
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

* [v2-window-that-shrinks-at-duplicates](../v2-window-that-shrinks-at-duplicates/README.md): Window that shrinks at duplicates (`O(n)` time, `O(n)` space)
