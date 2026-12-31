# 594. Longest Harmonious Subsequence — v2: Sort and slide a window

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-harmonious-subsequence/)

## Problem

A **harmonious** array has a difference of exactly 1 between its maximum and minimum. Return the length of the longest harmonious
subsequence of `nums`.

**Example**
```
[1,3,2,2,5,2,3,7] → 5 ([3,2,2,2,3]),   [1,2,3,4] → 2,   [1,1,1,1] → 0
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`

## Approach: Sort and slide a window

> In sorted order, the wanted numbers stand side by side.

**Two pointers.** Move the left end as long as the difference is larger than 1. If it is exactly 1, the window is a candidate.

* Time: **O(n log n)** — sorting; the window moves in O(n).
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0594/v2/LongestHarmoniousSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0594/v2/LongestHarmoniousSubsequenceTest.java` | JUnit 6 tests |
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

* [v1-try-each-number-as-the-smaller-one](../v1-try-each-number-as-the-smaller-one/README.md): Try each number as the smaller one (`O(n²)` time, `O(1)` space)
* [v3-count-pairs-of-adjacent-values](../v3-count-pairs-of-adjacent-values/README.md): Count pairs of adjacent values (`O(n)` time, `O(n)` space)
