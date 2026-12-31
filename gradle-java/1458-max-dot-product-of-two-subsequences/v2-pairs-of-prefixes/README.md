# 1458. Max Dot Product of Two Subsequences — v2: Pairs of prefixes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-dot-product-of-two-subsequences/)

## Problem

Choose non-empty subsequences of equal length from `nums1` and `nums2`. Return the largest possible dot product.

**Example**
```
[2,1,-2,5], [3,0,-6] → 18   (2·3 + (-2)·(-6))
[3,-2], [2,-6,7]     → 21
[-1,-1], [1,1]       → -1
```

**Constraints**
* up to `500` numbers each, from `-1000` to `1000`

## Approach: Pairs of prefixes

> Either the last two numbers are multiplied, or one of them is left out.

**DP with "start here".** `best[i][j]` is the answer for the first `i` and `j` numbers. Pair the last two: their product, plus `best[i-1][j-1]` if that is positive. Or leave out one of them. Because a negative rest is not used, the subsequences are never empty and never made worse. One row is enough.

* Time: **O(n · m)** — constant work per pair of prefixes.
* Space: **O(m)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1458/v2/MaxDotProduct.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1458/v2/MaxDotProductTest.java` | JUnit 6 tests |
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

* [v1-choose-every-next-pair](../v1-choose-every-next-pair/README.md): Choose every next pair (`O(2^(n+m))` time, `O(n)` space)
