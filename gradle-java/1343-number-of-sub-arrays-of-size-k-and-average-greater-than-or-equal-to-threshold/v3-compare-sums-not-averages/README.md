# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold — v3: Compare sums, not averages

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)

## Problem

Return the number of subarrays of length `k` whose average is at least `threshold`.

**Example**
```
[2,2,2,2,5,5,5,8], k = 3, threshold = 4          → 3
[11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5 → 6
```

**Constraints**
* `1 <= k <= arr.length <= 10^5`

## Approach: Compare sums, not averages

> An average of at least the threshold means a sum of at least k times the threshold.

**Fixed window.** Start with the sum lowered by `k · threshold`; a window counts if this value is not negative. Moving the window adds one element and removes one.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1343/v3/SubarraysAboveAverage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1343/v3/SubarraysAboveAverageTest.java` | JUnit 6 tests |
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

* [v1-add-up-each-window](../v1-add-up-each-window/README.md): Add up each window (`O(n · k)` time, `O(1)` space)
* [v2-prefix-sums](../v2-prefix-sums/README.md): Prefix sums (`O(n)` time, `O(n)` space)
