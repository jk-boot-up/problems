# 1877. Minimize Maximum Pair Sum in Array — v1: Counting sort

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/)

## Problem

Divide the elements of `nums` (even length) into pairs so that the largest pair sum is as small as possible, and return it.

**Example**
```
[3,5,2,3]     → 7   ((3, 3), (5, 2))
[3,5,4,2,4,6] → 8
```

**Constraints**
* `2 <= n <= 10^5`, values up to `10^5`

## Approach: Counting sort

> Count the values and match from both ends of the value range.

**Pairs of values.** Two pointers move over the counters. Match as many pairs of the current values as possible, then move the pointer whose counter is used up.

* Time: **O(n + V)** — `V` is the largest value.
* Space: **O(V)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1877/v1/MinimizeMaxPairSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1877/v1/MinimizeMaxPairSumTest.java` | JUnit 6 tests |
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

* [v2-smallest-with-largest](../v2-smallest-with-largest/README.md): Smallest with largest (`O(n log n)` time, `O(1)` space)
