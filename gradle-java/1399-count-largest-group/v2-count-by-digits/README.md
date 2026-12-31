# 1399. Count Largest Group — v2: Count by digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-largest-group/)

## Problem

The numbers from 1 to `n` are grouped by their digit sum. Return how many groups have the largest size.

**Example**
```
13 → 4   ([1,10], [2,11], [3,12], [4,13])
2  → 2
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Count by digits

> Compute how many numbers have each digit sum without visiting the numbers.

**Digit DP.** Read `n` from the left. `free[s]` counts the prefixes with digit sum `s` that are already smaller than the prefix of `n`; they may take any next digit. The prefix equal to `n` may take a smaller digit and become free, or the digit of `n`. In the end, add `n` itself and remove the number 0.

* Time: **O(log² n)** — up to `9 · digits` sums for each digit, times 10.
* Space: **O(log n)** — one counter per digit sum.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1399/v2/LargestDigitSumGroups.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1399/v2/LargestDigitSumGroupsTest.java` | JUnit 6 tests |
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

* [v1-digit-sum-of-every-number](../v1-digit-sum-of-every-number/README.md): Digit sum of every number (`O(n log n)` time, `O(log n)` space)
