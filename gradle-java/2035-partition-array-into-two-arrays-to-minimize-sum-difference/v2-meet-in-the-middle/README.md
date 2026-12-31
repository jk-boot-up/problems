# 2035. Partition Array Into Two Arrays to Minimize Sum Difference — v2: Meet in the middle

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

## Approach: Meet in the middle

> Split the input into two halves, list the subset sums of each by size, and pair them up.

**Half and half.** Choosing `k` numbers from the left half means choosing `n - k` from the right half. For each `k`, list the sums of both kinds. The chosen total should be as close as possible to half of everything: sort both lists and move two pointers
towards each other.

* Time: **O(n · 2^n)** — subset sums and sorting of 2^n values per half.
* Space: **O(2^n)** — the sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2035/v2/MinimumPartitionDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2035/v2/MinimumPartitionDifferenceTest.java` | JUnit 6 tests |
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

* [v1-choose-n-numbers-directly](../v1-choose-n-numbers-directly/README.md): Choose n numbers directly (`O(4^n)` time, `O(n)` space)
