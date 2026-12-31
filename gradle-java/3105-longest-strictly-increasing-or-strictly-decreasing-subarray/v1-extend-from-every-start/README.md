# 3105. Longest Strictly Increasing or Strictly Decreasing Subarray — v1: Extend from every start

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/)

## Problem

Return the length of the longest contiguous subarray that is strictly increasing or strictly decreasing.

**Example**
```
[1,4,3,3,2] → 2
[3,3,3,3]   → 1
[3,2,1]     → 3
```

**Constraints**
* `1 <= nums.length <= 50`

## Approach: Extend from every start

> For each start, run as far as possible in both directions of change.

**Brute force.** From each index, count how long the values keep rising, and how long they keep falling.

* Time: **O(n²)** — a run per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3105/v1/LongestMonotonicSubarray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3105/v1/LongestMonotonicSubarrayTest.java` | JUnit 6 tests |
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

* [v2-two-run-lengths](../v2-two-run-lengths/README.md): Two run lengths (`O(n)` time, `O(1)` space)
