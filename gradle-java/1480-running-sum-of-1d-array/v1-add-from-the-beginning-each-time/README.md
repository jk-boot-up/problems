# 1480. Running Sum of 1d Array — v1: Add from the beginning each time

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/running-sum-of-1d-array/)

## Problem

Return the running sum: `runningSum[i] = nums[0] + … + nums[i]`.

**Example**
```
[1,2,3,4] → [1,3,6,10],   [1,1,1,1,1] → [1,2,3,4,5]
```

**Constraints**
* `1 <= nums.length <= 1000`

## Approach: Add from the beginning each time

> Compute every sum on its own.

**Brute force.** Each sum repeats all additions of the one before.

* Time: **O(n²)** — `i` additions for the sum at `i`.
* Space: **O(n)** — the result, because the original numbers are still needed.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1480/v1/RunningSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1480/v1/RunningSumTest.java` | JUnit 6 tests |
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

* [v2-prefix-sums](../v2-prefix-sums/README.md): Prefix sums (`O(n)` time, `O(1)` space)
