# 1413. Minimum Value to Get Positive Step by Step Sum — v1: Try start values

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/)

## Problem

Starting from a positive `startValue`, add the numbers of `nums` one after another. Return the smallest start value for which the sum is never below 1.

**Example**
```
[-3,2,-3,4,2] → 5
[1,2]         → 1
[1,-2,-3]     → 5
```

**Constraints**
* `1 <= nums.length <= 100`

## Approach: Try start values

> Test 1, 2, 3 … until the sum stays positive.

**Trial.** For each start value, walk through the numbers and stop if the sum falls below 1.

* Time: **O(n · V)** — `V` is the answer.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1413/v1/MinimumStartValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1413/v1/MinimumStartValueTest.java` | JUnit 6 tests |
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

* [v2-lowest-prefix-sum](../v2-lowest-prefix-sum/README.md): Lowest prefix sum (`O(n)` time, `O(1)` space)
