# 1524. Number of Sub-arrays With Odd Sum — v2: Count prefix parities

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/)

## Problem

Return the number of subarrays with an odd sum, modulo `10^9 + 7`.

**Example**
```
[1,3,5]         → 4
[2,4,6]         → 0
[1,2,3,4,5,6,7] → 16
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Approach: Count prefix parities

> A subarray sum is odd if exactly one of its two prefix sums is odd.

**Two counters.** Count how many prefix sums so far are even and odd (the empty prefix is even). If the current one is odd, each even one before it gives an odd subarray, and vice versa.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1524/v2/OddSumSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1524/v2/OddSumSubarraysTest.java` | JUnit 6 tests |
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

* [v1-add-up-from-each-start](../v1-add-up-from-each-start/README.md): Add up from each start (`O(n²)` time, `O(1)` space)
