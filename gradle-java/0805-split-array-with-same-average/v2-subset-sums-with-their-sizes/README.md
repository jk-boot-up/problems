# 805. Split Array With Same Average — v2: Subset sums with their sizes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-array-with-same-average/)

## Problem

Split `nums` into two non-empty arrays with the same average. Return whether this is possible.

**Example**
```
[1,2,3,4,5,6,7,8] → true   ([1,4,5,8] and [2,3,6,7])
[3,1]             → false
```

**Constraints**
* `1 <= nums.length <= 30`, `0 <= nums[i] <= 10^4`

## Approach: Subset sums with their sizes

> For each sum, one bit mask tells with how many elements it can be reached.

**Same average as the whole.** Then `k` chosen elements must have the sum `total · k / n`. So it is a knapsack problem with sum and size. `sizes[s]` has bit `k` set if some `k` elements have the sum `s`. A new element `x` turns `sizes[s]` into `sizes[s + x]`, shifted by one place. In the end, check all sizes `k < n` for which the needed sum is a whole number.

* Time: **O(n · total)** — all sums for each element.
* Space: **O(total)** — one mask per sum.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0805/v2/SplitSameAverage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0805/v2/SplitSameAverageTest.java` | JUnit 6 tests |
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

* [v1-meet-in-the-middle](../v1-meet-in-the-middle/README.md): Meet in the middle (`O(2^(n/2))` time, `O(2^(n/2))` space)
