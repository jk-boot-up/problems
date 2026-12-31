# 1749. Maximum Absolute Sum of Any Subarray — v3: Highest minus lowest prefix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/)

## Problem

Return the largest absolute value of the sum of any (possibly empty) subarray.

**Example**
```
[1,-3,2,3,-4]    → 5   ([2,3])
[2,-5,1,-4,3,-2] → 8   ([-5,1,-4])
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Highest minus lowest prefix

> Every subarray sum is the difference of two prefix sums, and the absolute value ignores their order.

**Extremes.** The largest difference between two prefix sums is maximum minus minimum. Whichever comes first only decides the sign. The empty prefix 0 counts too.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1749/v3/MaximumAbsoluteSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1749/v3/MaximumAbsoluteSumTest.java` | JUnit 6 tests |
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

* [v1-extend-from-each-start](../v1-extend-from-each-start/README.md): Extend from each start (`O(n²)` time, `O(1)` space)
* [v2-kadane-in-both-directions](../v2-kadane-in-both-directions/README.md): Kadane in both directions (`O(n)` time, `O(1)` space)
