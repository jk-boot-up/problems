# 1518. Water Bottles — v2: Each exchange costs x − 1 bottles

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/water-bottles/)

## Problem

You have `numBottles` full bottles. `numExchange` empty ones can be exchanged for a full one. Return how many bottles you can drink.

**Example**
```
9, 3  → 13
15, 4 → 19
```

**Constraints**
* `1 <= numBottles <= 100`, `2 <= numExchange <= 100`

## Approach: Each exchange costs x − 1 bottles

> An exchange takes x empty bottles and gives one back later, so the number of exchanges is a division.

**Net loss per exchange.** After drinking the new bottle, you have it empty again, so each exchange loses `x - 1` bottles. You can go on while at least `x` are left, which means that at least one always remains: `(n - 1) / (x - 1)` exchanges.

* Time: **O(1)** — one division.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1518/v2/WaterBottles.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1518/v2/WaterBottlesTest.java` | JUnit 6 tests |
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

* [v1-simulate-the-exchanges](../v1-simulate-the-exchanges/README.md): Simulate the exchanges (`O(log n)` time, `O(1)` space)
