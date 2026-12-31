# 638. Shopping Offers — v2: Memoize the remaining needs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shopping-offers/)

## Problem

`price[i]` is the price of one piece of item `i`. An offer contains numbers of pieces and, as its last entry, a price; it can be used any number of times. Buy exactly `needs` and return the lowest price.

**Example**
```
price = [2,5], special = [[3,0,5],[1,2,10]], needs = [3,2]               → 14
price = [2,3,4], special = [[1,1,0,4],[2,2,1,9]], needs = [1,2,1]        → 11
```

**Constraints**
* up to `6` items with needs up to `10`, up to `100` offers

## Approach: Memoize the remaining needs

> The cheapest way to buy the rest depends only on what is still needed.

**Top-down DP.** For given needs, the answer is the price without offers or, for each offer that fits, its price plus the answer for the remaining needs. Different orders of the same offers lead to the same needs, so store the results in a map with the list as key.

* Time: **O(11^n · s · n)** — `n` items, `s` offers: at most 11^n different needs.
* Space: **O(11^n)** — the stored results.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0638/v2/ShoppingOffers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0638/v2/ShoppingOffersTest.java` | JUnit 6 tests |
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

* [v1-offers-one-after-another](../v1-offers-one-after-another/README.md): Offers one after another (`O(k)` time, `O(n · d)` space)
