# 2035. Partition Array Into Two Arrays to Minimize Sum Difference — v1: Choose n numbers directly

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/)

## Problem

Divide the `2n` integers of `nums` into two arrays of length `n` so that the absolute difference of their sums is as small as possible. Return that difference.

**Example**
```
[3,9,7,3]        → 2
[-36,36]         → 72
[2,-1,0,4,-2,-9] → 0
```

**Constraints**
* `1 <= n <= 15`, `-10^7 <= nums[i] <= 10^7`

## Approach: Choose n numbers directly

> Go through the numbers and put each one in the first or the second array.

**Brute force.** Give each number a plus or minus sign, with exactly `n` of each. The difference is the absolute value of the signed sum.

* Time: **O(4^n)** — nearly all ways to choose half of 2n numbers.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2035/v1/MinimumPartitionDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2035/v1/MinimumPartitionDifferenceTest.java` | JUnit 6 tests |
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

* [v2-meet-in-the-middle](../v2-meet-in-the-middle/README.md): Meet in the middle (`O(n · 2^n)` time, `O(2^n)` space)
