# 1648. Sell Diminishing-Valued Colored Balls — v3: Lower the highest level

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sell-diminishing-valued-colored-balls/)

## Problem

A ball of a colour is worth the number of balls of that colour still in stock. Return the largest total for selling `orders` balls, modulo `10^9 + 7`.

**Example**
```
inventory = [2,5], orders = 4 → 14   (5 + 4 + 3 + 2)
inventory = [3,5], orders = 6 → 19   (5 + 4 + 3 + 3 + 2 + 2)
```

**Constraints**
* `1 <= inventory.length <= 10^5`, `orders <= min(sum, 10^9)`

## Approach: Lower the highest level

> Always sell from the largest piles; in sorted order whole levels can be sold at once.

**Sell in layers.** Sort the piles. The `w` largest piles are all at the same height `high` and can go down to the next pile's height `low`. That sells `w · (high - low)` balls at prices from `high` to `low + 1`: an arithmetic series. If fewer orders are left, sell full levels as far as possible and the rest at the next price.

* Time: **O(n log n)** — sorting; then one step per pile.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1648/v3/SellColoredBalls.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1648/v3/SellColoredBallsTest.java` | JUnit 6 tests |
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

* [v1-sell-one-ball-at-a-time](../v1-sell-one-ball-at-a-time/README.md): Sell one ball at a time (`O(k log n)` time, `O(n)` space)
* [v2-binary-search-on-the-last-price](../v2-binary-search-on-the-last-price/README.md): Binary search on the last price (`O(n log V)` time, `O(1)` space)
