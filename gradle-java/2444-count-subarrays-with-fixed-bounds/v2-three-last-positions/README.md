# 2444. Count Subarrays With Fixed Bounds — v2: Three last positions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/)

## Problem

Return the number of contiguous subarrays of `nums` whose minimum is `minK` and whose maximum is `maxK`.

**Example**
```
[1,3,5,2,7,5], minK = 1, maxK = 5 → 2
[1,1,1,1],     minK = 1, maxK = 1 → 10
```

**Constraints**
* `2 <= nums.length <= 10^5`

## Approach: Three last positions

> A start works if it is after the last forbidden value and not after the last minK or the last maxK.

**Count the starts.** For every end, remember the last positions of `minK`, of `maxK`, and of a value outside the bounds. A start must include both bounds, so it is at most the smaller of the first two, and it must lie after the forbidden value.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2444/v2/FixedBoundSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2444/v2/FixedBoundSubarraysTest.java` | JUnit 6 tests |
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

* [v1-running-minimum-and-maximum](../v1-running-minimum-and-maximum/README.md): Running minimum and maximum (`O(n²)` time, `O(1)` space)
