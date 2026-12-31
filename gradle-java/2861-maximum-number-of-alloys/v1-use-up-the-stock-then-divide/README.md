# 2861. Maximum Number of Alloys — v1: Use up the stock, then divide

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-alloys/)

## Problem

Machine `i` needs `composition[i][j]` units of metal `j` per alloy. `stock[j]` units are available, more cost `cost[j]` each. All alloys must come from a single machine. Return the largest number for a total price of at most `budget`.

**Example**
```
composition = [[1,1,1],[1,1,10]], stock = [0,0,0], cost = [1,2,3], budget = 15   → 2
composition = [[1,1,1],[1,1,10]], stock = [0,0,100], cost = [1,2,3], budget = 15 → 5
```

**Constraints**
* `1 <= n, k <= 100`, `budget, stock[j] <= 10^8`

## Approach: Use up the stock, then divide

> Sort the metals by when their stock runs out; between two such points the price per alloy is constant.

**Piecewise linear price.** Metal `j` is free for the first `stock / need` alloys. Sort the metals by this number. After a metal runs out, each further alloy costs `need · cost` more. Walk through the segments and see how far the budget reaches.

* Time: **O(k · n log n)** — sorting per machine.
* Space: **O(n)** — the sorted order.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2861/v1/MaximumAlloys.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2861/v1/MaximumAlloysTest.java` | JUnit 6 tests |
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

* [v2-search-the-number-per-machine](../v2-search-the-number-per-machine/README.md): Search the number per machine (`O(k · n · log V)` time, `O(1)` space)
