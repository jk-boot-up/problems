# 1027. Longest Arithmetic Subsequence — v1: Fix the first two elements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-arithmetic-subsequence/)

## Problem

Return the length of the longest arithmetic subsequence of `nums`: the differences of neighbours are all the same; elements may be skipped.

**Example**
```
[3,6,9,12]          → 4
[9,4,7,2,10]        → 3   (4, 7, 10)
[20,1,15,3,10,5,8]  → 4   (20, 15, 10, 5)
```

**Constraints**
* `2 <= nums.length <= 1000`, `0 <= nums[i] <= 500`

## Approach: Fix the first two elements

> Every pair fixes a difference; scan the rest for the elements that continue it.

**Follow each pair.** For `i < j`, the next expected value is known. Walk to the right and take the first match each time.

* Time: **O(n³)** — a scan for every pair.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1027/v1/LongestArithmeticSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1027/v1/LongestArithmeticSubsequenceTest.java` | JUnit 6 tests |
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

* [v2-dp-by-last-index-and-difference](../v2-dp-by-last-index-and-difference/README.md): DP by last index and difference (`O(n²)` time, `O(n · D)` space)
