# 2034. Stock Price Fluctuation — v2: Sorted map of prices with counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stock-price-fluctuation/)

## Problem

Records `(timestamp, price)` arrive in any order; a later record for the same timestamp corrects the earlier one. Support `update`, `current()` (price at the latest timestamp), `maximum()` and `minimum()`.

**Example**
```
update(1,10), update(2,5), current() → 5, maximum() → 10
update(1,3), maximum() → 5, update(4,2), minimum() → 2
```

**Constraints**
* up to `10^5` calls

## Approach: Sorted map of prices with counters

> Remove the old price of a corrected record from a sorted multiset.

**Two structures.** A hash map gives the price for a timestamp. A `TreeMap` counts how many timestamps have each price: a correction lowers the count of the old price and raises that of the new one. The first and last keys are the extremes.

* Time: **O(log n)** — per `update`, `maximum` and `minimum`; `current` takes O(1).
* Space: **O(n)** — one entry per timestamp.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2034/v2/StockPrice.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2034/v2/StockPriceTest.java` | JUnit 6 tests |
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

* [v1-two-heaps-with-lazy-removal](../v1-two-heaps-with-lazy-removal/README.md): Two heaps with lazy removal (`O(log n)` time, `O(u)` space)
