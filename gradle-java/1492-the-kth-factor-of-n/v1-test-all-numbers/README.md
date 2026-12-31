# 1492. The kth Factor of n — v1: Test all numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/the-kth-factor-of-n/)

## Problem

Return the `k`-th smallest factor of `n`, or -1 if there are fewer than `k`.

**Example**
```
n = 12, k = 3 → 3
n = 7, k = 2  → 7
n = 4, k = 4  → -1
```

**Constraints**
* `1 <= k <= n <= 1000`

## Approach: Test all numbers

> Count the factors from 1 to n.

**Direct.** Between `n / 2` and `n` there is no factor, so half of the numbers and `n` itself would do as well.

* Time: **O(n)** — one division per number.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1492/v1/KthFactor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1492/v1/KthFactorTest.java` | JUnit 6 tests |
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

* [v2-factors-in-pairs-up-to-the-root](../v2-factors-in-pairs-up-to-the-root/README.md): Factors in pairs up to the root (`O(√n)` time, `O(1)` space)
