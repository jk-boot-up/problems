# 3477. Fruits Into Baskets II — v1: Look at each basket

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Segment Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fruits-into-baskets-ii/)

## Problem

Each fruit type is placed from left to right into the leftmost free basket with at least its quantity; each basket holds only one type. Return how many types remain without a basket.

**Example**
```
fruits = [4,2,5], baskets = [3,5,4] → 1
fruits = [3,6,1], baskets = [6,4,7] → 0
```

**Constraints**
* `1 <= n <= 100`

## Approach: Look at each basket

> Search the first free and sufficient basket from the left.

**Simulation.** With at most 100 baskets, two loops are completely sufficient.

* Time: **O(n²)** — all baskets for each type.
* Space: **O(n)** — a mark per basket.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3477/v1/FruitsIntoBaskets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3477/v1/FruitsIntoBasketsTest.java` | JUnit 6 tests |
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

* [v2-leftmost-basket-that-is-large-enough](../v2-leftmost-basket-that-is-large-enough/README.md): Leftmost basket that is large enough (`O(n log n)` time, `O(n)` space)
