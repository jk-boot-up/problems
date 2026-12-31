# 1464. Maximum Product of Two Elements in an Array — v1: All pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/)

## Problem

Choose two different indices `i` and `j` and return the largest value of `(nums[i] - 1) * (nums[j] - 1)`.

**Example**
```
[3,4,5,2] → 12
[1,5,4,5] → 16
[3,7]     → 12
```

**Constraints**
* `2 <= nums.length <= 500`, `1 <= nums[i] <= 1000`

## Approach: All pairs

> Compute the product for each pair.

**Brute force.** Two nested loops.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1464/v1/MaxProductOfTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1464/v1/MaxProductOfTwoTest.java` | JUnit 6 tests |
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

* [v2-sort](../v2-sort/README.md): Sort (`O(n log n)` time, `O(1)` space)
* [v3-track-the-two-largest](../v3-track-the-two-largest/README.md): Track the two largest (`O(n)` time, `O(1)` space)
