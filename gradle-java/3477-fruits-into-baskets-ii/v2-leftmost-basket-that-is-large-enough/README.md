# 3477. Fruits Into Baskets II — v2: Leftmost basket that is large enough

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

## Approach: Leftmost basket that is large enough

> A segment tree over the capacities finds the first fitting basket on the way down.

**Maximum of each range.** Every node stores the largest free capacity of its range. If the root is too small, no basket fits. Otherwise, go down: to the left child if its maximum is sufficient, else to the right one. The leaf reached is the leftmost fitting basket; set it to 0 and update the way up.

* Time: **O(n log n)** — one way down and up per fruit.
* Space: **O(n)** — the tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3477/v2/FruitsIntoBaskets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3477/v2/FruitsIntoBasketsTest.java` | JUnit 6 tests |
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

* [v1-look-at-each-basket](../v1-look-at-each-basket/README.md): Look at each basket (`O(n²)` time, `O(n)` space)
