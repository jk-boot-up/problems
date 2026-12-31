# 1523. Count Odd Numbers in an Interval Range — v1: Count one by one

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/)

## Problem

Return how many odd numbers lie in `[low, high]` (inclusive).

**Example**
```
low = 3, high = 7  → 3   (3, 5, 7)
low = 8, high = 10 → 1   (9)
```

**Constraints**
* `0 <= low <= high <= 10^9`

## Approach: Count one by one

> Begin at the first odd number and go on in steps of two.

**Simple loop.** `low | 1` is the first odd number that is not below `low`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1523/v1/CountOddsInRange.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1523/v1/CountOddsInRangeTest.java` | JUnit 6 tests |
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

* [v2-prefix-count-formula](../v2-prefix-count-formula/README.md): Prefix count formula (`O(1)` time, `O(1)` space)
