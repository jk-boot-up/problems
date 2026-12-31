# 3026. Maximum Good Subarray Sum — v1: All pairs of ends

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-good-subarray-sum/)

## Problem

A subarray is good if its first and last element differ by exactly `k`. Return the largest sum of a good subarray, or 0 if there is none.

**Example**
```
[1,2,3,4,5,6], k = 1  → 11
[-1,3,2,4,5], k = 3   → 11
[-1,-2,-3,-4], k = 2  → -6
```

**Constraints**
* `2 <= nums.length <= 10^5`, `1 <= k <= 10^9`

## Approach: All pairs of ends

> Extend from each start and check the last element.

**Brute force.** Keep the running sum and test the difference at every end.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3026/v1/GoodSubarraySum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3026/v1/GoodSubarraySumTest.java` | JUnit 6 tests |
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

* [v2-smallest-prefix-for-each-first-value](../v2-smallest-prefix-for-each-first-value/README.md): Smallest prefix for each first value (`O(n)` time, `O(n)` space)
