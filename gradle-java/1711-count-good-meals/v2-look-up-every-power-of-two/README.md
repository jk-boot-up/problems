# 1711. Count Good Meals — v2: Look up every power of two

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-meals/)

## Problem

Two different items form a good meal if the sum of their values is a power of two. Return the number of good meals modulo `10^9 + 7`; items with equal values count separately.

**Example**
```
[1,3,5,7,9]     → 4
[1,1,1,3,3,3,7] → 15
```

**Constraints**
* `1 <= n <= 10^5`, values from `0` to `2^20`

## Approach: Look up every power of two

> Only 22 sums are possible, so ask the map for each missing partner.

**Like Two Sum, 22 times.** The largest sum is `2^21`, so the powers `2^0 … 2^21` are candidates. For each value, look up how many earlier items have the value `power - x`, then add the value to the map.

* Time: **O(22 · n)** — 22 lookups per item.
* Space: **O(n)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1711/v2/GoodMeals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1711/v2/GoodMealsTest.java` | JUnit 6 tests |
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

* [v1-test-all-pairs](../v1-test-all-pairs/README.md): Test all pairs (`O(n²)` time, `O(1)` space)
