# 376. Wiggle Subsequence — v1: Best subsequence ending here

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/wiggle-subsequence/)

## Problem

A **wiggle sequence** has differences that strictly alternate between positive and negative (a single element, or two different
elements, also count). Return the length of the longest wiggle **subsequence** of `nums`.

**Example**
```
[1,7,4,9,2,5]               → 6
[1,17,5,10,13,15,10,5,16,8] → 7
[1,2,3,4,5,6,7,8,9]         → 2
```

**Constraints**
* `1 <= nums.length <= 1000`

## Approach: Best subsequence ending here

> Store for each number the longest one that ends with a rise and with a fall.

**DP over pairs.** A rise to `nums[i]` continues a subsequence that ended with a fall at a smaller number, and the other way around. All numbers before are tested, although only the neighbour matters.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two lengths per number.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0376/v1/WiggleSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0376/v1/WiggleSubsequenceTest.java` | JUnit 6 tests |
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

* [v2-up-down-greedy](../v2-up-down-greedy/README.md): Up/down greedy (`O(n)` time, `O(1)` space)
