# 898. Bitwise ORs of Subarrays — v1: All subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bitwise-ors-of-subarrays/)

## Problem

Return the number of different values of the bitwise OR over all non-empty subarrays of `arr`.

**Example**
```
[0]     → 1
[1,1,2] → 3   (1, 2, 3)
[1,2,4] → 6
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`, `0 <= arr[i] <= 10^9`

## Approach: All subarrays

> Extend every start and put each OR value into a set.

**Brute force.** The OR of a longer subarray is the previous one OR the new element.

* Time: **O(n²)** — all subarrays.
* Space: **O(n · 31)** — the different values.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0898/v1/SubarrayBitwiseOrs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0898/v1/SubarrayBitwiseOrsTest.java` | JUnit 6 tests |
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

* [v2-values-ending-here](../v2-values-ending-here/README.md): Values ending here (`O(n · 31)` time, `O(n · 31)` space)
