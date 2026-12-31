# 179. Largest Number — v1: Select the best number each time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-number/)

## Problem

Given non-negative integers `nums`, arrange them so they form the largest possible number, and return it as a string.

**Example**
```
[10,2]          → "210"
[3,30,34,5,9]   → "9534330"
[0,0]           → "0"
```

**Constraints**
* `1 <= nums.length <= 100`, `0 <= nums[i] <= 10^9`

## Approach: Select the best number each time

> Search the number that should come next and move it to the front.

**Selection sort.** `a` belongs before `b` if the text `a + b` is larger than `b + a`. In each round, go through the remaining numbers and keep the best one. The order rule is the same as with a library sort, only the sorting is slower.

* Time: **O(n² · L)** — `n` rounds, texts of length `L`.
* Space: **O(n · L)** — the numbers as texts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0179/v1/LargestNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0179/v1/LargestNumberTest.java` | JUnit 6 tests |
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

* [v2-sort-by-concatenation-order](../v2-sort-by-concatenation-order/README.md): Sort by concatenation order (`O(n log n · L)` time, `O(n · L)` space)
