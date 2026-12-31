# 2342. Max Sum of a Pair With Equal Sum of Digits — v1: Compare all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/)

## Problem

Return the largest `nums[i] + nums[j]` with `i != j` for two numbers with equal digit sums, or `-1`.

**Example**
```
[18,43,36,13,7] → 54   (18 + 36, digit sum 9)
[10,12,19,14]   → -1
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Compare all pairs

> Compute all digit sums, then test every pair.

**Brute force.** The digit sums are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the digit sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2342/v1/EqualDigitSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2342/v1/EqualDigitSumTest.java` | JUnit 6 tests |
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

* [v2-largest-number-per-digit-sum](../v2-largest-number-per-digit-sum/README.md): Largest number per digit sum (`O(n · d)` time, `O(1)` space)
