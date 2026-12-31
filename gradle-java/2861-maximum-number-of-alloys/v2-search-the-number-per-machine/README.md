# 2861. Maximum Number of Alloys — v2: Search the number per machine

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

## Approach: Search the number per machine

> The price for x alloys grows with x, so search the largest affordable number for each machine.

**Binary search on the answer.** For `x` alloys, metal `j` costs `max(0, x · need - stock) · cost`. At most `stock + budget` alloys are possible, since each needs at least one unit of the first metal. Start the search for each machine at the best number so far.

* Time: **O(k · n · log V)** — `V` is at most 2 · 10^8.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2861/v2/MaximumAlloys.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2861/v2/MaximumAlloysTest.java` | JUnit 6 tests |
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

* [v1-use-up-the-stock-then-divide](../v1-use-up-the-stock-then-divide/README.md): Use up the stock, then divide (`O(k · n log n)` time, `O(n)` space)
