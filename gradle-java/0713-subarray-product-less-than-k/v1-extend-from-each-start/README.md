# 713. Subarray Product Less Than K — v1: Extend from each start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-product-less-than-k/)

## Problem

Given positive integers `nums`, return the number of contiguous subarrays whose product is **strictly less** than `k`.

**Example**
```
nums = [10,5,2,6], k = 100 → 8,   nums = [1,2,3], k = 0 → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`; `1 <= nums[i] <= 1000`; `0 <= k <= 10^6`

## Approach: Extend from each start

> Multiply from every start as long as the product is small enough.

**Brute force.** All numbers are at least 1, so the product never gets smaller; stop at the first product that is too large.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0713/v1/SubarrayProductLessThanK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0713/v1/SubarrayProductLessThanKTest.java` | JUnit 6 tests |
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

* [v2-sliding-window-on-the-product](../v2-sliding-window-on-the-product/README.md): Sliding window on the product (`O(n)` time, `O(1)` space)
