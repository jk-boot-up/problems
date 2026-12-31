# 2561. Rearranging Fruits — v2: Count the surplus, use the cheapest as helper

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rearranging-fruits/)

## Problem

Both baskets hold `n` fruits. Swapping a fruit from each basket costs the smaller of the two prices. Return the lowest total cost to make both baskets equal (as multisets), or -1.

**Example**
```
[4,2,2,2], [1,4,1,2] → 1
[2,3,4,1], [3,2,5,1] → -1
```

**Constraints**
* `1 <= n <= 10^5`, prices up to `10^9`

## Approach: Count the surplus, use the cheapest as helper

> Move the cheap half of the surplus fruits directly, or swap twice with the cheapest fruit of all.

**Surplus.** Count each price: plus for basket 1, minus for basket 2. An odd difference is impossible to fix. Half of each difference has to change sides. With `m` moving fruits there are `m / 2` swaps, and the cheaper half pays. Instead of a direct swap, two swaps with the cheapest fruit of all cost `2 · min`.

* Time: **O(n log n)** — the sorted map.
* Space: **O(n)** — counts and moving fruits.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2561/v2/RearrangingFruits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2561/v2/RearrangingFruitsTest.java` | JUnit 6 tests |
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

* [v1-sort-both-baskets](../v1-sort-both-baskets/README.md): Sort both baskets (`O(n log n)` time, `O(n)` space)
