# 2438. Range Product Queries of Powers — v2: Add the exponents

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-product-queries-of-powers/)

## Problem

`powers` is the sorted array of the fewest powers of 2 that sum to `n`. For every query `[l, r]`, return `powers[l] · … · powers[r]` modulo `10^9 + 7`.

**Example**
```
n = 15, queries = [[0,1],[2,2],[0,3]] → [2,4,64]
n = 2, queries = [[0,0]]              → [2]
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^5` queries

## Approach: Add the exponents

> A product of powers of two is a power of two whose exponent is the sum.

**Prefix sums of exponents.** The powers are the 1 bits of `n`. Store the prefix sums of their exponents. A query needs `2^(sum of exponents)`; the sum is at most 435, so all powers of 2 up to there are computed in advance.

* Time: **O(log n + q)** — constant time per query.
* Space: **O(1)** — at most 30 prefix sums and 436 powers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2438/v2/PowerRangeProducts.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2438/v2/PowerRangeProductsTest.java` | JUnit 6 tests |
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

* [v1-multiply-the-range](../v1-multiply-the-range/README.md): Multiply the range (`O(q log n)` time, `O(1)` space)
