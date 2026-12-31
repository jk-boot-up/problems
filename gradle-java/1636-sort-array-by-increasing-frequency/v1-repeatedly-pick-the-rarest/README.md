# 1636. Sort Array by Increasing Frequency — v1: Repeatedly pick the rarest

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-array-by-increasing-frequency/)

## Problem

Sort `nums` by increasing frequency of the values. Values with the same frequency are in decreasing order.

**Example**
```
[1,1,2,2,2,3]          → [3,1,1,2,2,2]
[2,3,1,3,2]            → [1,3,3,2,2]
[-1,1,-6,4,5,-6,1,4,1] → [5,-1,4,4,-6,-6,1,1,1]
```

**Constraints**
* `1 <= nums.length <= 100`, `-100 <= nums[i] <= 100`

## Approach: Repeatedly pick the rarest

> Find the next value by scanning all counts.

**Selection.** With only 201 possible values, use a count array. Again and again choose the value with the smallest count left (the larger one on ties), write it out and mark it as done.

* Time: **O(U²) + O(n)** — `U` is the number of possible values, 201 here.
* Space: **O(U)** — the counts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1636/v1/FrequencySort.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1636/v1/FrequencySortTest.java` | JUnit 6 tests |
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

* [v2-sort-by-count-then-value](../v2-sort-by-count-then-value/README.md): Sort by count, then value (`O(n log n)` time, `O(n)` space)
