# 1648. Sell Diminishing-Valued Colored Balls — v2: Binary search on the last price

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

## Approach: Binary search on the last price

> Find the lowest price that has to be accepted, then sell everything above it.

**Threshold.** Selling all balls with a price of at least `p` takes the sum of `max(0, pile - p + 1)`. Search the smallest `p` for which this does not exceed `orders`, add these series, and sell the remaining orders at price `p - 1`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1648/v2/SellColoredBalls.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1648/v2/SellColoredBallsTest.java` | JUnit 6 tests |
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
* [v3-lower-the-highest-level](../v3-lower-the-highest-level/README.md): Lower the highest level (`O(n log n)` time, `O(1)` space)
