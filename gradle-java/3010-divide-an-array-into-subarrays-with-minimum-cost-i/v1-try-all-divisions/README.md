# 3010. Divide an Array Into Subarrays With Minimum Cost I — v1: Try all divisions

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-an-array-into-subarrays-with-minimum-cost-i/)

## Problem

Divide `nums` into three consecutive non-empty parts. The cost of a part is its first element. Return the smallest total cost.

**Example**
```
[1,2,3,12] → 6
[5,4,3]    → 12
[10,3,1,1] → 12
```

**Constraints**
* `3 <= n <= 50`, `1 <= nums[i] <= 50`

## Approach: Try all divisions

> Choose the start of the second and third part with two loops.

**Brute force.** Fast enough for 50 elements.

* Time: **O(n²)** — all pairs of starts.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3010/v1/ThreePartsMinimumCost.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3010/v1/ThreePartsMinimumCostTest.java` | JUnit 6 tests |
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

* [v2-two-smallest-after-the-first](../v2-two-smallest-after-the-first/README.md): Two smallest after the first (`O(n)` time, `O(1)` space)
