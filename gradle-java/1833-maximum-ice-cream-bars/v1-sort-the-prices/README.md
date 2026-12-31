# 1833. Maximum Ice Cream Bars — v1: Sort the prices

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-ice-cream-bars/)

## Problem

`costs[i]` is the price of a bar. Return the largest number of bars that can be bought with `coins` coins.

**Example**
```
[1,3,2,4,1], coins = 7    → 4
[10,6,8,7,7,8], coins = 5 → 0
[1,6,3,1,2,5], coins = 20 → 6
```

**Constraints**
* `1 <= costs.length, costs[i] <= 10^5`, `1 <= coins <= 10^8`

## Approach: Sort the prices

> Sort and buy until the money is not enough.

**Comparison sort.** The same greedy idea; it does not depend on the size of the prices.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1833/v1/IceCreamBars.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1833/v1/IceCreamBarsTest.java` | JUnit 6 tests |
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

* [v2-counting-sort](../v2-counting-sort/README.md): Counting sort (`O(n + P)` time, `O(P)` space)
