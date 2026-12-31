# 813. Largest Sum of Averages — v1: Try all splits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-sum-of-averages/)

## Problem

Split the array into at most `k` neighbouring, non-empty parts. The score is the sum of the averages of all parts. Return the largest score.

**Example**
```
[9,1,2,3,9], k = 3     → 20.0   (9 + 2 + 9)
[1,2,3,4,5,6,7], k = 4 → 20.5
```

**Constraints**
* `1 <= k <= n <= 100`

## Approach: Try all splits

> Choose the end of the first part, then split the rest.

**Recursion.** The same suffixes are solved again and again, so this only works for short arrays.

* Time: **O(2^n)** — all ways to set the borders.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0813/v1/SumOfAverages.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0813/v1/SumOfAveragesTest.java` | JUnit 6 tests |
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

* [v2-one-more-part-per-round](../v2-one-more-part-per-round/README.md): One more part per round (`O(k · n²)` time, `O(n)` space)
