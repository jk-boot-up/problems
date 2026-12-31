# 2918. Minimum Equal Sum of Two Arrays After Replacing Zeros — v2: Compare the smallest sums

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/)

## Problem

Replace every 0 in both arrays by a positive integer so that both have the same sum. Return the smallest possible sum or -1.

**Example**
```
[3,2,0,1,0] and [6,5,0] → 12
[2,0,2,0] and [1,4]     → -1
```

**Constraints**
* up to `10^5` elements, values up to `10^6`

## Approach: Compare the smallest sums

> Replace each zero by 1 first; whoever has the smaller sum needs a zero to catch up.

**Lower bounds.** With ones in place of all zeros, each array has its smallest possible sum. No common sum can be below the larger of both. The array with the smaller sum can be raised to any higher value if it has at least one zero; otherwise its sum is fixed.

* Time: **O(n + m)** — one pass over each array.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2918/v2/MinimumEqualSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2918/v2/MinimumEqualSumTest.java` | JUnit 6 tests |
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

* [v1-really-fill-in-the-numbers](../v1-really-fill-in-the-numbers/README.md): Really fill in the numbers (`O(n + m)` time, `O(n + m)` space)
